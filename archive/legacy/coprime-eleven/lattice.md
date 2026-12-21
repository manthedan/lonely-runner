# The local bounds and their certificate

This proves the local estimates used in [§§6–7](bounds.md).
The argument uses only single sites, edges and triangles.
In particular the same inequalities hold for the three-valued
function used in §7.2.

## 8. Which shifts forbid a pair?

There are three settings. Each has an ambient probability space
$`\Omega`$, a function $`f:\Omega\to\{0,1/3,1\}`$, and an assumed
additive triple primitive on a set $`R_0`$ of primes. Let
$`E_f=3\mathbb E_\Omega f-1`$. An active prime is a member of
$`R_0`$ dividing one of the three positions. The primitive condition
ensures it divides exactly one.

* **Exterior (§6).** Here $`\Omega=G\setminus qG`$, $`f=1_Y`$ and the
  assumed triple lies in $`C`$ and is primitive on $`R_0=R'`$.
* **The split (§7.2).** Here $`\Omega=D`$, $`f=V`$ and the assumed
  triple lies in $`W`$ and is primitive on $`R_0=P`$. Its entries
  are all nonzero at seven and eleven.
* **Completing pairs (§7.3).** Here $`\Omega=D`$, $`f=1_X`$ and the
  assumed triple lies in the retained part of $`U`$ and is
  primitive on $`R_0=P`$.

In all settings, let $`a`$ be any position of the triple. Translation
by $`a`$ preserves the uniform measure on $`\Omega`$. Call the edge
between $`v`$ and $`v+a`$ **valid** if no $`p\in R_0`$ divides both
$`v`$ and $`a`$. On a valid edge, if one endpoint has value one under
$`f`$, the other has value zero. In the exterior case, $`v`$ is
nonzero at $`q`$, so two ones would give a triple of $`B`$ primitive
on $`R`$. In the split case two positive entries including a one
would give a primitive triple in $`W`$ meeting $`X`$. In the third case
two ones would contradict $`a\in U`$. These assertions also hold
for edges with step $`-a`$, by exchanging endpoints.

It follows that the sum of $`f`$ on the vertices of a single point,
a valid edge or a triangle of valid edges is at most one. Indeed
without a one each value is at most a third. Vertices are counted
with multiplicity even if their images coincide.

### 8.1. The estimates to be checked

The three masks of the triple are groups of primes
$`P_1,P_2,P_3`$, ordered by nonincreasing size. Their union is
the active set. We give a table of upper bounds for $`1000E_f`$,
with $`r`$ the total number of active primes. All possible
assignments with the given restrictions are tested.

| Name | Possible active primes | $`r`$ | Largest group | Bound |
| :--- | :--- | :--- | ---: | ---: |
| `Y7a` | $`11,13,17,19,23`$ | $`1,2,3`$ | 3 | 40 |
| `Y7b` | $`11,13,17,19,23`$ | $`4,5`$ | 5 | 67 |
| `Y11` through `Y19` | members of $`P`$ above $`q`$ | $`1,\ldots,\#R'`$ | 4 | 70 |
| `W` | $`13,17,19,23`$ | $`1,\ldots,4`$ | 4 | 58 |
| `Ua` | $`13,17,19,23`$ | $`1,2,3`$ | 1 | 29 |
| `Ub` | $`11,13,17,19,23`$ | $`1,2,3`$ | 1 | 41 |
| `Uc` | all six | $`1,2,3`$ | 1 | 53 |

The table uses the upper bounds on the mask masses of $`f`$
from [§§6–7](bounds.md). All are indexed by **exact** masks on
$`R_0`$, even at primes which cannot be active in that row.
For the exterior case the mask law is relative to $`\Omega`$,
so the factor $`q/(q-1)`$ has already been included. The function
`scenarios` produces these data and `assignments`
partitions the permitted active primes into three groups,
allowing any remaining primes to be inactive.

### 8.2. Coordinates

Write the three positions with signs so that they sum to zero,
and permute the signed entries to $`\alpha,\beta,\gamma`$ in order
of the groups above. In particular $`\alpha+\beta=-\gamma`$.
For a uniform $`v\in\Omega`$ consider the lattice of sites

```math
v+i\alpha+j\beta,\qquad (i,j)\in\mathbf Z^2.
```

The directions $`(1,0),(0,1),(1,1)`$ correspond to the steps
$`\alpha,\beta,-\gamma`$. When there are no active primes, all edges
are valid. The triangle at $`(0,0),(1,0),(1,1)`$ then gives
$`3\mathbb E f\le1`$ by translation invariance, covering also
$`q=23`$ in §6.

For $`p\in P_k`$ define the residue $`t_p(v)`$ by dividing $`v`$ modulo
$`p`$ by $`\beta`$ for $`k=1`$, and by $`\alpha`$ for $`k=2,3`$. The
denominators are nonzero by primitivity. The change at site
$`(i,j)`$ is

```math
t_p(v+i\alpha+j\beta)=t_p(v)+L_k(i,j)\pmod p,
  \qquad L(i,j)=(j,i,i-j).
```

The third coordinate uses $`\alpha=-\beta\bmod p`$. Every edge of
direction $`k`$ has constant coordinate $`L_k`$. It is valid exactly
when no residue of the corresponding group at the site is zero.
At a uniform site the active residues are independent and
uniform by the Chinese remainder theorem. The exterior restriction
at $`q`$ does not change this law.

## 9. A weighted cover

A template specifies a triple $`g`$ of upper bounds on group sizes
and a radius $`K`$. The template for each ordered triple of group
sizes is in `TEMPLATES` of [check.py](check.py). Every assigned
prime satisfies $`2K+1\le p`$. Use residues in $`[-K,K]`$ in each
coordinate, so there is no ambiguity about which integer a residue
denotes. For a point $`v\in\Omega`$ record

```math
D_k(v)=\{t_p(v):p\in P_k\}\cap[-K,K]
  \qquad(1\le k\le3).
```

This is a set, forgetting multiplicity. It has size at most $`g_k`$.

### 9.1. Shape inequalities

The six shapes in `SHAPES` are one point, the three edges
from the origin in the indicated directions and the two triangles
with other vertices drawn from $`(0,1),(1,0),(1,1)`$ and containing
$`(1,1)`$. For a shape $`S`$ use the windows

```math
I_k=[-K-\min_{z\in S}L_k(z),\ K-\max_{z\in S}L_k(z)].
```

At an anchor $`a\in\Omega`$ record the sets
$`A_k=\{t_p(a):p\in P_k\}\cap I_k`$. For each edge of direction
$`k`$ with endpoint $`z\in S`$, we require $`-L_k(z)\notin A_k`$.
The value tested belongs to $`I_k`$ since the range of $`L_k`$ on
the shape has length at most $`K`$. Thus this requirement, checked
by `valid`, makes every edge valid. Write $`\pi(S,A)`$ for
the probability of the prescribed anchor sets.

For these anchor sets, put a nonnegative weight $`c(S,A)`$ on
the shape inequality

```math
\sum_{(i,j)\in S} f(a+i\alpha+j\beta)\le1.
```

Average over all anchors, using only those having the prescribed
sets. This costs $`c(S,A)\pi(S,A)`$ on the right. At a point $`v`$
the contribution to the coefficient of $`f(v)`$ from vertex
$`z=(i,j)\in S`$ is $`c(S,A)`$ when the anchor $`v-i\alpha-j\beta`$
has these sets, and zero otherwise. This can be checked from
$`D(v)`$ alone, since its actual anchor sets are

```math
(D_k(v)-L_k(z))\cap I_k. \tag{8}
```

Indeed $`I_k+L_k(z)\subseteq[-K,K]`$. This also proves (8) when
several primes yield the same residue.

The probability $`\pi(S,A)`$ equals the product over groups of the
following fractions, where $`l=|I_k|`$ and $`s=|A_k|`$.

```math
\frac{\sum_{j=0}^s(-1)^j\binom{s}{j}
\prod_{p\in P_k}(p-l+s-j)}
{\prod_{p\in P_k}p}.
```

In each group the residues inside its window must hit all the
prescribed elements and no others. This formula is therefore
inclusion-exclusion, computed by `count`.

### 9.2. Mask inequalities

There is one more possible contribution. Put
$`J(v)=\{k:0\in D_k(v)\}`$. For each nonempty $`J\subseteq\{1,2,3\}`$,
let $`m_J`$ be the sum of the available mask mass bounds for $`f`$
over exact masks $`M`$ with

```math
\{k:M\cap P_k\ne\varnothing\}=J.
```

Thus $`\mathbb E[f(v)1_{\{J(v)=J\}}]\le m_J`$. With weight $`d_J`$
on this inequality we pay $`d_Jm_J`$ on the right and include
$`d_J`$ in the coefficient at every point having $`J(v)=J`$.

### 9.3. Checking the weights

For each template the same weights must work for all its assigned
cases. They are given by [covers.dat](covers.dat). A shape line
consists of the template letter, the zero-based shape index,
the three anchor sets as comma-separated integers or a dot for
the empty set, then a positive integer. A mask line has index
$`-1`$ followed by $`\sum_{k\in J}2^{k-1}`$ and a positive integer.
Divide each final integer by $`10^8`$ to get the weight. All
unlisted weights are zero.

The checker first verifies that the coefficient of $`f(v)`$ from
(8) and §9.2 is at least one for every triple of sets
$`D_k(v)\subseteq[-K,K]`$ of sizes at most $`g_k`$. This includes all
possible point data, without requiring that every triple of
sets be attainable. Thus

```math
\mathbb E f\le
  \sum_{S,A}c(S,A)\pi(S,A)+\sum_J d_Jm_J.
```

Finally it verifies, for every allowed assignment, that three
times this right side minus one is at most the threshold in §8.1
divided by one thousand. All probabilities and mask bounds use
the scale $`L`$ of §5.2, divisible by every product of active
primes. The functions `incidences`, `charge` and
`covers` implement the coefficient, cost and total checks.
No optimization algorithm or floating-point tolerance is needed
to verify the inequalities.
