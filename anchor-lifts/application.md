# A family of dilations in the first list

[Main theorem](README.md) · [Proof](proof.md)

## 1. Statement

Use the scales $`A,L`$ and additional lists $`V_i`$ in [Theorem 1](README.md#2-result), with $`1\le L\le N`$. Take positive integers $`\ell`$ in a common range $`D\le\ell\le 2D`$ with $`1\le D\le L`$, using only $`\ell\le L`$. Let

```math
M_\ell=A L/\ell,\qquad L_\ell=L/\ell.
```

Use a further list $`V_0\subset [Y_0/2,Y_0]`$ with $`Y_0=N h`$ and $`h\ge1`$. Suppose that $`F_\ell`$ are measurable time sets with

```math
\sum_\ell |F_\ell|\gtrsim L/(N A^2). \tag{13}
```

On each such set require the following conditions at every $`t\in F_\ell`$.

* The first list $`V_0`$ at time $`\ell t`$ has $`\gtrsim N/L_\ell`$ hits at scale $`M_\ell`$ after deleting a most populated center.
* The additional lists at time $`t`$ have $`\gtrsim N/L_i`$ hits at their respective scales $`M_i=L_i A_i`$, with any optional center conditions from Theorem 1.

Assume either of the two hypotheses below.

1. $`V_0`$ lies in a centered integral progression of rank at most two and volume $`\lesssim N`$, and $`L/D`$ is smaller than $`N^{1/2}`$ by a fixed power.
2. $`h,L/D`$ satisfy one line of the table in [Cluster Heights, Theorem 1](../cluster-heights/README.md#1-the-result), including the extensions in [Low Directions, Theorem 1](../low-directions/README.md#1-the-enlarged-range), with a fixed power of slack in both upper bounds.

**Corollary 2.** Then $`A\lesssim h`$, and the scales of the additional lists satisfy (3). There is a single centered integral progression

```math
P=\{a' i+b' j: |i|\le I',\ |j|\le J'\},\qquad
I'\ge J'\ge1,\qquad I'J'\asymp_* N
```

with $`\max(|a'|I',|b'|J')\lesssim Y_0`$ which is injectively parametrized even on dilation by some $`R\asymp_*A`$. It contains $`\gtrsim N`$ labels of $`V_0`$ represented with $`j\ne0`$. It also contains $`\gtrsim N`$ labels of each additional list with $`L_i/A_i^2\lesssim L/A^2`$, with the same optional conclusions about the axis in Theorem 1. For its second optional conclusion it is enough to assume that $`L`$ is below $`N^{1/2}`$ by a fixed power.

No bound on the sizes of the **speeds** in these additional lists is needed. The graph restriction on the first list in hypothesis 2 uses $`L/D`$, even if the multipliers $`\ell`$ vary over an entire dyadic interval. The case $`D=1`$ and $`\ell=1`$ already allows inverse theorems at equal levels with height hypotheses just in the first list.

## 2. Extracting a fixed piece

If hypothesis 1 holds, take $`V'=V_0`$. Under hypothesis 2 we show we can pass to some fixed $`V'\subset V_0`$ in a centered progression of volume $`\lesssim N`$, retaining (13) and the hit requirements for $`V'`$ after deleting its own most populated center.

Fix a sufficiently small constant $`\lambda>0`$. Remove disjoint pieces of at least $`N^{1-\lambda}`$ labels while available on centered progressions of rank at most two and volume $`\le N^{1+\lambda}`$. On the remainder the probability of attaining

```math
N^{-\delta} N/L_\ell
```

hits at $`\ell t`$ after deleting one largest center is at most $`N^{-\delta} L_\ell/(N A^2)`$ for some fixed $`\delta>0`$.

This follows at once from [Cluster Heights, Theorem 1](../cluster-heights/README.md#1-the-result) for a single list, with the stated extensions. A failure as $`\delta\downarrow0`$ would force another such piece on a subsequence, because $`\ell t`$ is uniform and the stated scale requirements hold for all $`\ell`$. Summation over $`\ell`$ costs at most a constant factor relative to $`L/(N A^2)`$.

By [the second-center bound](../cluster-heights/boxes.md#1-fixed-pieces) we may also discard the sets with a second center carrying $`\ge N^{1-\tau}/L_\ell`$ hits for a small fixed $`\tau>0`$, at a total cost

```math
\lesssim\sum_\ell \frac{L_\ell}{N A^2}
  \frac{L_\ell N^{4\tau}}N
```

saving a power against (13). Thus on any piece, including the remainder, changing the deletion rule from that of the whole list to that of the piece costs at most $`N^{1-\tau}/L_\ell`$ hits.

Take $`\lambda\downarrow0`$ sufficiently slowly. The two discarded contributions can be made negligible in (13), and the hit threshold on the remainder negligible against the original count. The deletion errors across all the subpower many pieces are also negligible. Selecting a piece per time and then a single piece over the aggregate gives the assertion. All the additional conditions were kept in these restrictions.

In either case $`|V'|\gtrsim N`$. Indeed by the [raw count tail](../raw-center-tail/tail.md#1-statement), the probability of the required count in this list at each $`\ell`$ is at most

```math
\lesssim (|V'|/N)^2 L_\ell/(N A^2).
```

The level exceeds the mean by a power, and summing the resulting bounds gives the claim by (13).

## 3. The approximations and the axis

Write the progression containing $`V'`$ in the form $`a x+b y`$ with lengths $`I\ge J\ge1`$. We may assume $`I J\asymp_* N`$ and $`\max(|a|I,|b|J)\lesssim Y_0`$ by [normalization of a piece](../cluster-planes/concentration.md#2-normalizing-a-piece). Apply [the plane lemma](../cluster-planes/concentration.md#3-a-plane-of-hits) at $`\ell t`$. It gives nonzero steps $`a,b`$, a positive integer $`q\lesssim L_\ell`$ and (2) with $`d=q\ell`$. The lemma only needs the count after one center deletion, the volume bound, and $`A`$ growing by a power. Its integral identity is $`q n=r x+s y`$ for every hit on this progression at time $`\ell t`$.

Make one measurable choice of these integers per time and multiplier. Each $`d`$ accounts for subpowers of $`\ell`$ by the divisor bound. Thus taking the union of times with the same $`d`$ gives events satisfying (1) and (2), with every required count on the additional lists. We have $`A\lesssim h`$ since the [injective box in the proof of (5)](proof.md#1-the-two-approximations) has size $`\asymp_*N A^2`$ and lies in an interval of length $`\lesssim A Y_0`$.

Theorem 1 now gives the scale conclusions and the common progression. Its lengths may be taken with $`I'\ge J'`$ by increasing $`I'`$ if necessary, shrinking the properness factor by a subpower. To see that $`V'`$ supplies $`\gtrsim N`$ labels off axis, observe that by the plane lemma all hits with $`y=0`$ have one center and off this axis each center has at most $`2J`$ hits. Indeed proportionality of the pairs $`(x,y)`$ follows from $`br-as\ne0`$, and $`y\ne0`$ then determines $`x`$.

The count after passing to $`y\ne0`$ and deleting one largest center is therefore still $`\gtrsim N/L_\ell`$, as $`J\lesssim\sqrt N`$ and $`L_\ell`$ is smaller than $`\sqrt N`$ by a fixed power. The raw tail estimate at the end of §2 forces the required cardinality. The [basis change](proof.md#4-the-labels) preserves the axis and its complement. The bound $`J\lesssim\sqrt N`$ also verifies the sufficient condition given in the last sentence of Corollary 2 for the optional single-center assertion.
