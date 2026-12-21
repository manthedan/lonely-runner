# All the roles

[Theorems](README.md) · [Prime lifts](lifts.md) · [Records](records.md)

## 1. Keeping fixed pieces

Assume (1). The [raw bound](../raw-center-tail/tail.md#1-statement) gives $`|E|\lesssim \sigma_i`$ for each $`i`$, hence $`\sigma_i\asymp_*\sigma`$ for all $`i`$ by their geometric mean and the fixed number of roles. By [Prime lifts §1](lifts.md#1-few-hits-at-each-remaining-center) we can keep measure $`\gtrsim\sigma`$ with $`\gtrsim N/L_i`$ selected hits in each role, at most $`\lesssim1`$ selected hits at any one center. Indeed for each fixed power cutoff in that argument one may require any fixed positive fraction of these counts on all but any fixed small fraction of $`E`$, by the same contradiction. Take the cutoff slowly to zero. This works also for subpower enlargements of the radii.

For fixed $`\lambda>0`$ peel disjoint pieces from each role as long as $`N^{1-\lambda}`$ labels in a centered progression of volume at most $`N^{1+\lambda}`$ remain available. There are at most $`N^\lambda`$ pieces per role. The remainders satisfy [Records (9)](records.md#3-consequence-for-subsets). In each remainder the selected count is at most the hit count after its own deletion plus $`\lesssim1`$. Let $`\lambda\downarrow0`$ sufficiently slowly that all the exceptional sets there cost less than half our measure and the remainders take a negligible fraction of the selected hits elsewhere.

We can now fix one piece $`V_i'`$ per role with $`\gtrsim N/L_i`$ selected hits on a common set of measure $`\gtrsim\sigma`$, by pigeonholing over the tuples of pieces. Within these pieces we may still delete any single center, since $`N/L_i`$ grows by a power.

## 2. A single common progression

Use [Cluster Planes, Individual Concentration §§2–4](../cluster-planes/concentration.md#2-normalizing-a-piece) for these pieces. To check the range, the normalization requires just the piece sizes $`\gtrsim N`$, their height bounds and the progression volumes. The plane argument uses $`M_i (N/L_i)/N=A_i`$ growing by a power. Thus the same argument applies with our widths, absorbing subpower enlargements in its estimates. In the notation there, each role has a proper enlarged box $`P_i^+`$ of size $`n_i\asymp_* N A_i^2`$ with polynomial heights and a selection by time of $`q_i\lesssim L_i`$ with $`|F_{P_i^+}(q_i t)|\ge9/10`$. We also get $`A_i\lesssim h_i`$.

The [merging argument](../cluster-planes/common.md#1-the-level-and-multiplier-length) through the construction of the common progression applies. Here are the length checks.

* In (10) there the first term is $`\asymp_*\sigma^2`$, negligible against $`\sigma`$ by $`L_i\le N^{1-\epsilon}`$. The same comparison in both directions gives $`n_i\asymp_* n_j`$ and then $`A_i\asymp_*A`$, $`M_i\asymp_*M`$ for all $`i`$.
* For a common denominator, take their base $`n=\max_i n_i`$ and multiplier bound $`\asymp_* \max_i L_i`$. If the latter grows by a fixed power it is still below $`n^{1-\tau}`$ for all sufficiently small fixed $`\tau>0`$. Use the [full range of Paired Peaks](../paired-peaks/README.md#1-event-theorem). Thus all the ratios $`q_i/(q_i,q_j)`$ are subpower after discarding a negligible set and using a slow diagonal. For subpower lengths this is immediate.

* After fixing the ratios and denominator there remains $`\gtrsim1/n`$ measure of times. The small sumset and plane lifts of §§2–3 there require the enlarged side bounds to grow by a power, as supplied by $`A_i`$. They yield $`h_i\asymp_*h`$ and (13) there. The integral change of steps in §4 there gives (2), with the required enlarged injectivity.

For the off-axis conclusion apply [the plane of hits](../cluster-planes/concentration.md#3-a-plane-of-hits) in this common progression to each retained piece. All its hits with $`y=0`$ lie at a single center by the plane equation. They account for at most $`\lesssim1`$ selected hits by §1. Thus on restricting to $`y\ne0`$ and again deleting an arbitrary center we still have $`\gtrsim N/L_i`$ hits on measure $`\gtrsim\sigma_i`$. By the raw tail the number of these labels is $`\gtrsim N`$ since reducing the list size by a power would also reduce the mean by a power. This completes necessity without any comparison of $`J`$ to $`N/L_i`$.

## 3. Sufficiency at longer multipliers

Assume condition 2 of Theorem 1. Write $`L=M/A`$. We give the changes to [Cluster Planes, Converse](../cluster-planes/converse.md) for the larger $`L`$. Use one representation with $`y\ne0`$ of each label under consideration, thus getting $`\gtrsim N`$ coordinate pairs per role. We may take these to have subpower content $`\gcd(x,y)`$. In fact for $`D>1`$ there are $`O(I J/D)`$ pairs with $`x y\ne0`$ and content at least $`D`$, by counting multiples. If $`I`$ or $`J`$ is subpower this bound is still valid. Pairs with $`x=0`$ number $`O(J)\lesssim\sqrt N`$. Replacing the pairs by their primitive representatives and retaining at most one of the two signs per direction only loses subpower factors.

Let $`W_i`$ denote the resulting sets of primitive representatives, $`w_i=|W_i|\gtrsim N`$. Choose $`Q_0\asymp_* L`$ by multiplying $`L`$ by a sufficiently large subpower that

```math
B_0=M/Q_0,\quad B_0/R\to0,\quad
Q_0/(\log N)^2\to\infty,\qquad
(Q_0+I J/Q_0)\log Q_0=o(\min_i w_i).
```

These choices are possible since $`L\le N^{1-\epsilon+o(1)}`$, $`I J\asymp_*N`$ and $`R\asymp_* A`$. We have $`B_0\asymp_* A`$.

For $`Q_0<q\le2Q_0`$ prime and $`\ell`$ a direction modulo $`q`$ write $`w_i(q,\ell)`$ for the number of representatives in that direction. They all reduce to nonzero vectors. By [Plane Sieve, Theorem 1](../plane-sieve/README.md#1-results) in its dual form, on the containing ellipse with semiaxes $`2I,2J`$,

```math
\sum_q\sum_\ell
|w_i(q,\ell)-w_i/(q+1)|^2\ll (Q_0+I J/Q_0)w_i.
```

Consequently outside $`o(Q_0^2/\log Q_0)`$ pairs $`(q,\ell)`$ every role has $`w_i(q,\ell)\ge w_i/(4Q_0)`$.

Take $`\theta\in[0,1)`$ and integers $`r,s`$ with

```math
|a\theta-r|\le1/(10 B_0 I),\qquad
|b\theta-s|\le1/(10 B_0 J),\qquad b r-a s\ne0.
```

These $`\theta`$ have measure $`\gg 1/(B_0^2 I J)`$ by the [return argument](../cluster-planes/converse.md#3-returns-with-nonzero-determinant), using enlarged injectivity and $`B_0/R\to0`$.

For a prime not dividing $`b r-a s`$, the $`q`$ equations

```math
(r+a j)x+(s+b j)y=0\bmod q,\qquad 0\le j<q
```

give $`q`$ distinct directions. The excluded primes number $`O(\log N)`$. Thus for each such $`\theta`$ there are $`\gg Q_0^2/\log Q_0`$ good pairs $`(q,j)`$ by the prime count and the simultaneous sieve estimate. Restore the original pair $`(x,y)`$ of each contributing representative by its integer multiple. At

```math
t=(\theta+j)/q,\qquad n=((r+a j)x+(s+b j)y)/q
```

we have $`|(a x+b y)t-n|\le1/(5 B_0 q)\le1/M`$. The selected centers in each role are distinct by $`b r-a s\ne0`$ and the choice of one pair per rational direction. Their number is $`\gtrsim N/L_i`$, still so after one deletion.

As in [Distinct branches](../cluster-planes/converse.md#4-distinct-branches), contributing times at different primes are disjoint. Indeed the integer points of the first role satisfy a single primitive plane equation by the plane argument of §2 and the displayed numerator formula, primitive since $`q\nmid b r-a s`$. Its positive coefficient $`q`$ of $`n`$ is unique. For fixed $`q`$ the map from $`(\theta,j)`$ to $`t`$ is injective. Integrating with $`dt=d\theta/q`$ therefore gives measure $`\gtrsim Q_0/(B_0^2 I J)\asymp_*\sigma`$. This proves sufficiency.
