# All labels at the times of one valuation range

[Main results and proof index](README.md)

## 1. The statement for a joint limit

Take disjoint lists $`H,L_0`$ on the real speed scale $`B`$, with (2) of [Theorem 2](README.md#2-a-finite-consequence) on $`H`$. At one fixed prime $`p`$ suppose

```math
e_v=\nu_p(v)-a_N
```

is tight in both directions on both lists, in the sense of (1) with $`|e_v|`$ on both. Take joint limits of their two root processes as below. Additional compact metric labels chosen deterministically at each speed may be included.

At each limiting time carrying at least one $`H`$ root, form one mark from **all** the $`H,L_0`$ roots at that time, keeping the types. Write $`Z`$ for this process. Let $`Y`$ consist of the $`L_0`$ roots grouped at all other times. The two processes are measurable from the raw root configurations by exhaustion over bounded windows.

**Proposition 3.** The process $`Z`$ is marginally Poisson, and $`Z,Y`$ have disjoint $`\lambda`$ values almost surely. In any joint limit with further observations $`F,J`$ as in [Theorem 1](README.md#1-independence-from-a-common-shear), the process $`Z`$ is independent of $`(Y,F,J)`$. In particular $`F`$ may include the joint limiting observation of all upper lists for which $`e_v\to+\infty`$ uniformly.

Only one root from $`H`$ is needed in the distinct-time estimate, regardless of the other roots carried by the mark. There is no requirement on pairs inside $`L_0`$.

## 2. Joint root limits

Use the [common-time construction](../poisson-separation/arithmetic.md#1-joint-limits), recording at each speed the label

```math
(x_v,u_v)=(v/B,p^{-a_N}v)
```

together with its type and optional extra labels. The tag $`u_v`$ is taken in $`\mathbb Q_p`$. Use compact tag windows and the vague topology there. The raw root data at speed $`v`$ are

```math
s=NB(t-z),\qquad a=v(\beta-z),\qquad z\in\mathbb Q,
```

from one uniform point $`(t,\beta)`$ in the fundamental domain $`[0,1)\times\widehat{\mathbb Z}`$ of the compact quotient by diagonal rationals. All simultaneous real shifts and rational dilations preserve the law. Translation of the finite coordinate of the sample at $`p`$ by $`c p^{-a_N}`$ gives the shear $`a_p\mapsto a_p+c u_v`$.

Extract the label measure limits of $`N^{-1}\sum_v x_v\delta_{\ell_v}`$ on compact windows and joint subsequential limits of the counting measures as in the cited construction. On compact real speed ranges, omission of tags escaping to infinity costs vanishing expected counts in bounded root windows by tightness. By the same estimate the limit has $`u\ne0`$ almost surely on both lists. The symmetries pass to the limit by continuity on bounded sets, and the raw intensity bounds hold. For additional upper lists with $`e_v\to+\infty`$ use the same formula, allowing the tag zero in the limit. The shear acts trivially there.

We recall the finite observations. Restrict to a compact range of $`x_v`$, finite label bins with null limiting boundaries and the mark window $`a\in d^{-1}\widehat{\mathbb Z}`$, reading the product $`d a\bmod d^2`$. For a fixed positive integer $`d`$ these observations have the representation

```math
s=\frac{NB}d(T-n/v),\qquad d a\equiv-n\pmod{d^2},
  \qquad T\text{ uniform modulo }d^2. \tag{10}
```

Increasing $`d`$ by divisibility recovers all compact open residue tests. The distinct-time bound in [the common-time construction](../poisson-separation/arithmetic.md#1-joint-limits) applies jointly to all the lists, regardless of the tags. For two fixed speeds, the expected number of ordered pairs at different times in a single real interval of length $`\delta\le1`$ is $`O(\delta^2/N^2)`$ on these windows. This follows by counting nonzero multiples of $`\gcd(v,w)/(vw)`$ among differences of centers in the $`T`$ coordinate. Thus grouping into equal times converges jointly in law on finite windows with null boundaries. There is also a uniform second moment bound for the number of times in compact windows, using the same pair estimate and the first moment bound.

At any common time in the two finite processes,

```math
a_p/u_v=p^{a_N}(\beta_p-z)
```

is common to all roots. Hence this property passes to the limit by grouped convergence and continuity where $`u\ne0`$. It gives the required common $`\lambda`$ on $`Y`$ and on the enlarged marks of $`Z`$.

## 3. Poisson marks read from the first list

Fix finite windows as in §2. Keep only times with an $`H`$ root in a specified such window. Assign that time to the least speed in $`H`$ witnessing the window. At a proposed label $`v`$ read

```math
g=\gcd(n,v),\qquad b=v/g,\qquad n/g\bmod d^2.
```

At the same center the available labels of **either** list are precisely the multiples $`w`$ of $`b`$, with residue

```math
-(w/b)(n/g)\bmod d^2.
```

Consequently every test of the two lists at the center through their finite label bins and residues is available. This includes all capped counts of roots of either type and the assignment rule. At most one label of $`H`$ is admitted at a center.

For each mark class one can test membership of $`s`$ in any fixed finite union of bounded intervals, since the error variable in the [fixed-period Poisson law](../poisson-rows/levels.md#1-the-level) is $`N(vT-n)=d x_v s`$. The law applies with $`M=d^2`$ by (2). Its unconditional conclusion is that the count is asymptotically Poisson with its own mean. The mean converges by the second moment bound for the number of times. The limiting count is therefore Poisson. As in [the construction of the marked law](../poisson-separation/arithmetic.md#2-poisson-law-of-the-higher-process), testing all subunions gives independent void indicators on disjoint cells. Subdivide time and add the occupied-cell indicators to obtain independent Poisson counts by local finiteness and distinctness of the times.

We detail the exhaustion since some times in the new process may have no $`H`$ root in the particular window in which a test is made. Keep a fixed family of disjoint cells testing bounded time windows and finite mark bins of the two types, vanishing on an empty observation of those bins. Apply the preceding argument requiring a witness from $`H`$ in an increasing sequence of windows, using common levels and refinements for all tests. In the limiting root process the cell counts increase to the desired counts for $`Z`$. Their means are bounded by the mean number of individual roots in the original tested windows. Hence the counts converge with their means, and independence and the Poisson laws pass to the limit. These tests generate the process by exhaustion. This proves the marginal Poisson assertion.

## 4. No common coordinate at different times

On the cross pairs $`H\times L_0`$ one has

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
```

for each fixed $`J`$ by [the linear-scale observation](../poisson-rows/close.md#1-a-linear-scale-observation). Apply [the fixed residue pair estimate](../poisson-rows/close.md#2-a-pair-estimate-with-fixed-residues) to (10), using labels $`d^2v,d^2w`$ with $`T/d^2`$ uniform modulo one. The heights do not change. The expected number of pairs of individual roots at different times in two finite test cells is the product of the two raw means plus $`o(1)`$. The deterministic label bins merely select the lists in that estimate.

It follows that the limiting expected cross-pair measure of raw roots off equal times is bounded by the product of the two raw reference measures $`ds\,\sigma(d\ell)\,da`$. Indeed first use cells on separated time intervals, truncating the count products to pass to the limit. Exhaust the intervals and use the generating cells. This product measure gives zero mass to equality $`a_p/u=a'_p/u'`$ by the nonzero tags and the nonatomic Haar coordinate.

If a point of $`Z`$ and a point of $`Y`$ shared a $`\lambda`$, the times would necessarily differ by construction. An $`H`$ root of that $`Z`$ point and an $`L_0`$ root of the $`Y`$ point would contradict the preceding bound. This proves the disjointness. The grouping into $`Z,Y`$ respects all symmetries. Theorem 1 now proves Proposition 3.
