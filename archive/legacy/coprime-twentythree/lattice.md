# The local inequalities and the finite certificate

We prove the local bounds used in [§6](bounds.md) and [§8](split.md).
The certificate adds inequalities on vertices, edges, triangles
and five-cycles, as well as upper bounds for masses on specified
divisibility patterns.

## 9. Valid edges

Each application starts from a hypothetical additive triple
primitive on a set $`J`$ of primes. An active prime is one in $`J`$
dividing one of the three entries. Each such prime divides just
one entry by primitivity. Use a probability space $`\Omega`$ and a
function $`f:\Omega\to\{0,1/3,1\}`$ as follows.

* **Exterior (§6).** Take $`\Omega=D\setminus qD`$, $`f=1_Y`$ and
  $`J=J'`$ of that section. The triple lies in $`C_1`$.
* **Splitting (§8.2).** Take $`\Omega=D`$, $`f=V`$ and $`J=P`$.
  The triple lies in $`W'`$.
* **Completing pairs (§8.4).** Take $`\Omega=D`$, $`f=1_X`$ and $`J=P`$.
  The triple lies in the retained part of $`U`$. The allowed
  active primes are the subset specified in §8.4, even though
  all nine primes are tested.

For any entry $`a`$ of the triple, translation by $`a`$ preserves
uniform measure on $`\Omega`$. Call the edge between $`v`$ and $`v+a`$
**valid** if no prime of $`J`$ divides both $`v`$ and $`a`$. On a valid
edge, if one endpoint has value one, the other has value zero.
In the exterior case $`v`$ is nonzero at $`q`$, so two ones would
give a forbidden triple in the current set. In the split case,
two positive values including a one would give a primitive
triple in $`W`$ meeting $`X`$. In the third case two ones would
contradict $`a\in U`$. These statements also apply to a step
$`-a`$ after exchanging endpoints.

The sum of $`f`$ at a single site, a valid edge or a triangle of
valid edges is at most one. Indeed without a one each value
is at most a third. For a five-cycle of valid edges the sum
is at most two. Without a one the sum is at most $`5/3`$. With
a one, its two neighbors vanish and the remaining two vertices
form an edge. Count vertices with multiplicity even if their
images coincide.

### 9.1. Required bounds

Put $`E_f=3\mathbb E_\Omega f-1`$. We show $`E_f\le0`$ at zero or one
active prime. For two or more active primes, we prove the
following upper bounds on $`10000 E_f`$.

* In §6 each position has at most one active prime, all in
  $`J'`$. Use threshold 84 at two active primes and 198 at
  three. The labels `Yq.2` and `Yq.3` in the checker
  include the specific prime $`q`$ being removed.
* In §8.2 use 300 for `Wa`, at most one active prime
  per position. Use 292 for `Wb`, at most two per
  position and at most five in total. Active primes avoid
  seven and thirteen.
* In §8.4 use its table of thresholds and allowed primes.
  Each position has at most one active prime.

All mask bounds supplied by §§6 and 8 are on exact masks
relative to $`J`$, even at primes which cannot be active.
For the exterior they have already been scaled by $`q/(q-1)`$
to be relative to $`\Omega`$.

### 9.2. Coordinates

Order the masks of the triple as groups $`P_1,P_2,P_3`$ by
nonincreasing size. Break ties by lexicographic order of
the increasing lists of primes. Sign the triple to sum to
zero and permute those signed entries to $`\alpha,\beta,\gamma`$
in group order. Thus $`\alpha+\beta=-\gamma`$.

For $`v\in\Omega`$ take sites

```math
v+x\alpha+y\beta,\qquad (x,y)\in\mathbf Z^2.
```

Directions $`(1,0),(0,1),(1,1)`$ correspond to steps
$`\alpha,\beta,-\gamma`$. For $`p\in P_k`$ define $`t_p(v)`$ modulo $`p`$
by dividing $`v`$ by $`\beta,-\alpha,\alpha`$ for $`k=1,2,3`$
respectively. These denominators are nonzero by primitivity.
Then

```math
t_p(v+x\alpha+y\beta)=t_p(v)+L_k(x,y)\pmod p,
  \qquad L(x,y)=(y,-x,x-y).
```

The third coordinate uses $`\beta=-\alpha\bmod p`$. On an edge
in direction $`k`$ the coordinate $`L_k`$ is constant. The edge
is valid exactly when none of the residues in that group at
the site is zero. At a uniform site all active residues are
independent and uniform by the Chinese remainder theorem.
The exterior restriction at $`q`$ leaves this law unchanged.

### 9.3. At most one active prime

If there are no active primes all edges are valid. Averaging
over the triangle at $`(0,0),(1,0),(1,1)`$ gives
$`3\mathbb E f\le1`$. If the only active prime is $`p`$, it belongs
to $`P_1`$. Let $`b_j`$ be the mean on $`t_p(v)=j`$, $`j\in\mathbf F_p`$.
For $`j\ne0`$ there is a valid triangle through the two sites
$`v,v+\alpha`$ and either $`v+\alpha+\beta`$ or $`v-\beta`$. Thus

```math
2b_j+b_{j\pm1}\le1\qquad(j\ne0).
```

Averaging the inequalities with the neighboring index zero gives
$`b_{-1}+b_0+b_1\le1`$. Pair the remaining $`p-3`$ indices consecutively.
The two means at any consecutive nonzero indices sum to at most
$`2/3`$ by adding the two inequalities between them. Thus again
$`3\mathbb E f\le1`$.

## 10. Weighted covers

A template specifies a triple $`g`$ of upper bounds on group sizes,
and how to record the residues in each coordinate. In the
following table a positive entry $`K`$ denotes the clipped window
$`[-K,K]`$. A negative entry $`-p`$ means the full set of residues
modulo the indicated prime, represented by $`0,\ldots,p-1`$.

| Template | $`g`$ | Windows | Assignments |
| :--- | :--- | :--- | :--- |
| A | $`(1,1,1)`$ | $`(4,4,4)`$ | All groups of size at most one, seven inactive |
| B | $`(2,2,1)`$ | $`(4,4,4)`$ | At least one group of size two |
| C | $`(1,1,1)`$ | $`(-7,9,9)`$ | Seven active, except the cases of D |
| D | $`(1,1,1)`$ | $`(-7,-19,-23)`$ | Active set $`\{7,19\}`$ or $`\{7,19,23\}`$ |

Only the cases of §9.1 at two or more active primes are
assigned. When seven is active, thirteen is inactive in all
these cases. The function `assignments` considers
all partitions of the allowed active primes into three groups
and an inactive part, using §9.1 and the order of §9.2.
Each prime in a clipped coordinate satisfies $`2K+1\le p`$.
A full coordinate is either empty or has the indicated prime.

At each site $`v`$ record the sets $`D_k(v)`$ of residues $`t_p(v)`$
in the indicated windows, dropping multiplicities. Each has
size at most $`g_k`$.

### 10.1. Shapes

The twelve shapes in `SHAPES` of [check.py](check.py)
are one point, three edges, two triangles and six five-cycles.
Each is specified by an ordered list of lattice vertices,
returning to the first vertex when there is more than one.
The checker verifies all steps.

For a shape $`S`$ define the anchor windows $`I_k`$ as follows.
For a clipped coordinate use

```math
I_k=[-K-\min_{z\in S}L_k(z),\ K-\max_{z\in S}L_k(z)].
```

For a full coordinate keep the same residue system as before,
doing all translations modulo its prime. At an anchor
$`a\in\Omega`$ record the sets $`A_k`$ of the residues $`t_p(a)`$ in
$`I_k`$ for each group. For every edge of direction $`k`$ with endpoint
$`z\in S`$ require $`-L_k(z)\notin A_k`$. The value tested belongs to
$`I_k`$, since in clipped coordinates the range of $`L_k`$ on the
shape has length at most $`K`$. This test in `valid`
ensures every edge of the shape is valid.

Let $`\pi(S,A)`$ be the probability of prescribed anchor sets.
Put weight $`c(S,A)\ge0`$ on the inequality

```math
\sum_{(x,y)\in S} f(a+x\alpha+y\beta)\le h(S),
```

where $`h(S)=2`$ for a five-cycle and one otherwise. Averaging
over anchors, using only those with these sets, costs
$`h(S)c(S,A)\pi(S,A)`$ on the right. At a point $`v`$ the contribution
to the coefficient of $`f(v)`$ from vertex $`z=(x,y)\in S`$ is
$`c(S,A)`$ if the anchor $`v-x\alpha-y\beta`$ has these sets, and
zero otherwise. Its actual anchor sets can be computed from
the data at $`v`$ alone by

```math
(D_k(v)-L_k(z))\cap I_k. \tag{10}
```

Indeed $`I_k+L_k(z)`$ lies within the point window in each
coordinate. This remains valid with repeated hits at a residue.

The probability $`\pi(S,A)`$ equals the product over groups of the
following fractions, with $`l=|I_k|`$ and $`s=|A_k|`$ in group $`k`$,

```math
\frac{\sum_{j=0}^s(-1)^j\binom{s}{j}
\prod_{p\in P_k}(p-l+s-j)}
{\prod_{p\in P_k}p}.
```

The residues in a group must hit every element of the prescribed
set and no other element of its window. The formula is
inclusion-exclusion, computed by `count`.

### 10.2. Mask inequalities

Put $`J(v)=\{k:0\in D_k(v)\}`$. For each nonempty
$`I\subseteq\{1,2,3\}`$ let $`m_I`$ be the sum of the available
mask mass bounds on $`f`$ over exact masks $`M`$ with

```math
\{k:M\cap P_k\ne\varnothing\}=I.
```

Thus $`\mathbb E[f(v)1_{\{J(v)=I\}}]\le m_I`$. With weight $`d_I\ge0`$
on this inequality, pay $`d_I m_I`$ on the right and include $`d_I`$
in the coefficient of $`f(v)`$ at each point with $`J(v)=I`$.

### 10.3. Verifying the weights

For each template the same weights must work in all its assigned
cases. They are given by [covers.dat](covers.dat). A shape line
contains the template letter, the zero-based shape index, the
three anchor sets as comma-separated integers or dots for empty
sets, and a positive integer. A mask line has index $`-1`$ followed
by $`\sum_{k\in I}2^{k-1}`$ and a positive integer. Divide each final
integer by $`10^9`$ for the weight. Unlisted weights are zero.

The checker first verifies that the coefficient of $`f(v)`$ from
(10) and §10.2 is at least one at every triple of point sets
of sizes at most $`g_k`$. This includes every possible site, even
though some triples of sets may not be attainable. Thus

```math
\mathbb E f\le\sum_{S,A}h(S)c(S,A)\pi(S,A)+\sum_I d_I m_I.
```

For each assignment it then verifies that three times the
right side minus one is at most the threshold in §9.1 divided
by ten thousand. The probabilities and mask bounds use the
scale $`L`$ of §5.2, divisible by every product of active primes.
The functions `incidences`, `charge` and
`covers` check the coefficients, costs and totals.
No optimization algorithm or floating-point tolerance is needed
to verify these inequalities.
