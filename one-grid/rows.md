# From repeated multiples to many directions

## 1. Proposition

Use $`N,H`$ and the loss convention in [Projected sampling](projected.md#1-proposition), requiring only $`\nu>2`$ here. Take $`K\lesssim H^2`$ points $`t`$ of the circle, separated by $`\gtrsim1/(NH)`$. Let $`L\lesssim H`$ be at least a fixed positive power of $`H`$. For each $`t`$, at least $`\gtrsim L`$ distinct integers $`m\asymp_* H`$ have $`mt`$ in a set of $`J`$ given bins of the partition into $`N`$ equal intervals. Suppose

```math
J\lesssim KL^2/H^2. \tag{1}
```

Write $`n_q(U)`$ for the number of points with a reduced $`a/q`$ within $`U/(NH)`$, with $`q`$ a positive integer and $`U\ge1`$.

**Proposition.** For any fixed $`c>0`$ it is impossible to have

```math
\sum_{q\sim Q} n_q(U)^2\le (QU)^2 H^{-c} \tag{2}
```

throughout $`QU\lesssim H^2`$. Here $`q\sim Q`$ means $`Q\le q<2Q`$, and dyadic $`Q,U`$ suffice.

This assertion also applies with a subpower loss in (2) or if $`K`$ is replaced in (1) by a quantity comparable up to subpowers.

## 2. Counting alternatives

For a given pair $`t,t'`$ let $`\mathcal L`$ consist of all triples of integers $`(m,m',a)`$ with $`|m|,|m'|\lesssim H`$ and

```math
|m t-m't'-a|\le 1/N.
```

Use representatives of $`t,t'`$ in $`[0,1)`$. Take the implicit bounds large enough for all our multipliers. The triples of $`\mathcal L`$ have rank at most two, by taking a determinant and using $`H^2/N=o(1)`$.

In rank two, projection to the first two coordinates is injective on the real span. Otherwise all projected pairs are collinear, and cross multiplication shows the last coordinates have the same proportionality since the error is $`\lesssim H/N`$.

Write $`g=|\mathcal L|`$ in rank two. There is an integer $`\Delta`$ with

```math
1\le\Delta\lesssim H^2/g,\qquad
\max(\|\Delta t\|,\|\Delta t'\|)\lesssim H/(Ng). \tag{3}
```

Indeed apply the linear map

```math
(m,m',a)\mapsto (m/H,m'/H,N(mt-m't'-a)).
```

Triangulate the convex hull using every image point as a vertex. There are at least $`g-2`$ triangles, by inserting points successively. One has area $`\lesssim1/g`$ since all images lie in a subpower ball in their plane. Take the differences of its vertices from one vertex. The first two coordinates give (3) for the absolute determinant $`\Delta`$ of the original multiplier pairs. The other two minors give the remaining claims in (3), by expanding against the last coordinate.

Consequently

```math
\sum_{t,t':\ \mathrm{rank}\ 2}g^2
  \lesssim H^{4-c}. \tag{4}
```

In fact, at fixed dyadic scale $`g`$ put $`P=H^2/g`$. For $`\Delta\lesssim P`$ count all $`t`$ with $`\|\Delta t\|\lesssim P/(NH)`$, giving counts $`b_\Delta`$. Reducing the approximations gives $`q\mid\Delta`$ and $`|u|\lesssim P/\Delta`$ in the convention $`t=a/q+u/(NH)`$. Thus for $`\Delta\sim D`$, by the divisor bound and (2),

```math
\sum_{\Delta\sim D} b_\Delta^2
  \lesssim\sum_{Q\le 2D\ \mathrm{dyadic}}
  \frac DQ\sum_{q\sim Q}n_q(U)^2
  \lesssim P^2 H^{-c},
```

taking a common $`U\lesssim P/D`$ large enough. This gives (4) by (3).

## 3. Many multipliers divisible by a single integer

Keep $`\asymp_* L`$ active multipliers at each $`t`$. For an ordered pair $`m,n`$ of them use as its image the two bins of $`mt,nt`$. Write $`R=H/L`$. We can restrict to

```math
(m,n)\lesssim R \tag{5}
```

while retaining $`\gtrsim K L^2`$ occurrences $`(t,m,n)`$. Indeed at fixed $`m`$ multiply the subpower divisor bound by the count of multiples of each large divisor among $`n\lesssim H`$. Taking the subpower factor in (5) sufficiently large proves the claim.

Two occurrences giving the same image have either the same ratio $`m:n`$ or belong to a pair $`t,t'`$ of rank two. Pairs of occurrences of the latter kind number at most the left side of (4), since each gives two members of $`\mathcal L`$. For a fixed image and a fixed ratio $`a:b`$ in lowest terms, the number of representations with $`(m,n)\le B`$ is $`\lesssim B^2`$. To see this put $`m=da,n=db`$. For fixed $`d`$, comparison with one representation at $`t_0`$ using this $`d`$ gives

```math
\|ad(t-t_0)\|,\ \|bd(t-t_0)\|\le1/N.
```

Cross multiplying shows the two corresponding nearest integers are in proportion $`a:b`$ since $`H/N=o(1)`$ up to subpowers. Thus $`t-t_0`$ lies within $`\lesssim1/(NH)`$ of a multiple of $`1/d`$, giving $`\lesssim d`$ choices by separation. Sum over $`d\le B`$.

Keeping one dyadic gcd band with $`\gtrsim K L^2`$ occurrences and upper endpoint $`B\lesssim R`$, Cauchy now gives

```math
H^4\lesssim (K L^2)^2/J^2\lesssim H^{4-c}+K L^2 B^2.
```

It follows that $`K\asymp_* H^2`$, $`B\asymp_* R`$, $`J\asymp_* L^2`$. For $`\gtrsim K`$ of the points, some integer $`d_t\asymp_* R`$ divides at least $`\gtrsim L`$ active multipliers. Indeed take points with $`\gtrsim L^2`$ pairs in the band and fix a first multiplier with $`\gtrsim L`$ partners. Its possible gcds have subpower cardinality.

## 4. Many additive edges

At each of these points keep only active multiples of $`d_t`$ and write them as $`d_t m`$ with $`m`$ from a set $`M_t`$ of $`\asymp_* L`$ positive integers $`\asymp_* L`$. At least $`\gtrsim L^2`$ pairs $`m,n`$ from this set satisfy

```math
i m-j n=r k,\qquad k\in M_t, \tag{6}
```

for some $`1\le i,j\lesssim1`$ and $`0<|r|\lesssim1`$.

Indeed take $`1\le i,j\le D`$ for a sufficiently rapidly growing $`D=H^{o(1)}`$. At each $`k\in M_t`$, by Cauchy on $`im`$ modulo $`k`$, the number of solutions to the congruence is at least $`D^2|M_t|^2/k`$. Exact equalities $`im=jn`$ cost $`\lesssim D L`$ by the divisor bound, with a subpower factor independent of the choice of $`D`$ by polynomial height.

Thus at least half the lower bound survives for a suitable $`D`$. Sum over $`k`$. Each pair $`m,n`$ is counted only subpower many times since $`k`$ divides the nonzero difference after choosing $`i,j`$. This proves the assertion, with the bound on $`r`$ from the size of $`k`$.

Use one witness per pair and fix $`i,j,r`$ on $`\gtrsim K L^2`$ occurrences, now with image the bins of $`d_t m t,d_t n t`$. Their image multiplicities have sum of squares $`\lesssim H^4`$ by (4) for different ratios and the bound from §3 for equal ratios after imposing $`(d_t m,d_t n)\lesssim R`$. This condition costs at most a small fraction by the proof of (5), again enlarging the subpower factor.

Keep images represented at least $`R^2 H^{-o(1)}`$ times each, with the threshold small enough to retain half the occurrences. This is possible by $`J\lesssim L^2`$, $`K L^2\asymp_* R^2 L^4`$. By Cauchy at least $`\gtrsim L^4`$ distinct images remain. Identify bins with their integer left indices in $`[0,N)`$. For the two indices $`a,b`$ of such an image, (6) implies that

```math
i a-j b
```

belongs to a set of size $`\lesssim L^2`$. Indeed it is within $`\lesssim1`$ of $`r c`$ modulo $`N`$, where $`c`$ is the bin of $`d_t k t`$ among the given $`J`$ bins, and the wrap has only subpower many choices.

By the [bipartite three-edge path argument](../common-residues/cells.md#6-two-residue-functions-with-one-common-error-set) applied to $`i a`$ and $`-j b`$ with size parameter $`L^2`$, there are two subsets of size $`\asymp_* L^2`$ with sumset of size $`\lesssim L^2`$, retaining at least $`\gtrsim L^4`$ edges between them. Thus the corresponding first indices form a set $`E_0`$ with $`|E_0+E_0|\lesssim L^2`$ by the [small sumset inequality](../common-residues/tools.md#2-small-sumsets), using the second subset as base. The multiplicity threshold gives at least $`\gtrsim K L^2`$ occurrences on the retained edges. Therefore at least $`\gtrsim K`$ points $`t`$ have $`\gtrsim L`$ multipliers $`m\in M_t`$ with $`m d_t t`$ in bins from $`E_0`$.

## 5. Rational consequence

Use the directions $`s=d_t t`$ at all these points. Every arc of length $`1/(NL)`$ contains at most $`\lesssim R^2`$ of them counted with multiplicity. Indeed each $`d_t\asymp_*R`$ has at most $`d_t`$ inverse branches, each of length $`\lesssim1/(NH)`$. These directions satisfy [the circle lemma](directions.md#1-lemma), since $`K/R^2\asymp_* L^2`$. There is a single positive integer $`q_*\lesssim L^2`$ such that for each direction

```math
\|k q_* s\|\lesssim L/N
```

with $`k\lesssim1`$ a positive integer allowed to vary.

Reducing the approximations to $`t`$ gives $`\lesssim R`$ denominator choices, since each divides $`d_t k q_*`$ and the divisor bound applies. Also $`q\max(1,|u|)\lesssim H L`$ for the reduced denominator and offset $`u=NH(t-a/q)`$. Select common dyadic ranges with $`\gtrsim K`$ representatives. By Cauchy,

```math
\sum_{q\sim Q} n_q(U)^2\gtrsim K^2/R\gtrsim H^2 L^2.
```

This contradicts (2) and proves the proposition.
