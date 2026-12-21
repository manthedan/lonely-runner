# Simultaneous high counts and a common axis

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a high level, a large hit count left after removing one center and a large count at a single center obey a joint cubic bound. Attaining the bound up to subpower factors forces a common centered progression with subpower shorter side. The lists contributing at a single center must have many labels on its long axis. We allow different label scales and impose no pair gcd condition.

## 1. Counts

Write $`\lesssim`$ and $`\asymp_*`$ for upper and two-sided comparisons allowing subpower factors $`N^{o(1)}`$, uniform over the indicated choices. Use the absolute exponent $`\alpha>4/11`$ of [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$. Fix $`0<\epsilon<1/10`$, $`C>3`$ and two disjoint nonempty finite index sets $`\mathcal R,\mathcal Z`$, both of fixed size. Assume

```math
H^{1/\alpha}\le N\le H^C,\qquad
H^\epsilon\le A\le M\le H,\qquad L=M/A.
```

For each $`i`$ take $`1\le h_i\le H`$, $`Y_i=N h_i`$ and a set $`V_i\subset[Y_i/2,Y_i]`$ of at most $`N`$ positive integers.

At uniform $`t\bmod 1`$ use a real lift. A hit in role $`i`$ is $`(v,n)\in V_i\times\mathbb Z`$ with $`|v t-n|\le1/M`$. Its center is $`n/v`$. In that role let $`C_i(t)`$ be the largest count at any one center, and $`T_i(t)`$ the total count minus $`C_i(t)`$. Both are zero in the absence of hits.

**Theorem 1.** Suppose a measurable set $`E`$ satisfies

```math
|E|\gtrsim \frac L{N A^2},\qquad
T_i(t)\gtrsim N/L\quad(i\in\mathcal R),\qquad
C_j(t)\gtrsim N/L\quad(j\in\mathcal Z)
  \quad(t\in E). \tag{1}
```

Put $`h=\max_{i\in\mathcal R}h_i`$ and $`h_0=\max_{j\in\mathcal Z}h_j`$. Then

```math
h_i\asymp_*h\quad(i\in\mathcal R),\qquad
h_j\asymp_*h_0\quad(j\in\mathcal Z),\qquad
h\gtrsim\max(A,h_0).
```

There exist nonzero integers $`a,b`$ and a progression

```math
P=\{a x+b y:x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},
  \qquad I\asymp_*N,\quad J\asymp_*1,\qquad
|a|\asymp_* h_0,\quad |b|\lesssim Nh, \tag{2}
```

proper after dilation by some $`R\asymp_* A`$. Thus the pairs of coefficients in the box enlarged by $`R`$ give distinct integers. For each $`i\in\mathcal R`$ at least $`\gtrsim N`$ labels from $`V_i`$ lie in $`P`$ with $`y\ne0`$. For each $`j\in\mathcal Z`$ at least $`\gtrsim N`$ labels from $`V_j`$ lie in $`P`$ with $`y=0`$. More precisely there are $`\gtrsim L`$ distinct positive integers $`e\asymp_* L`$ such that simultaneously in every role $`j\in\mathcal Z`$ at least $`\gtrsim N/L`$ labels are divisible by $`a e`$.

The hypotheses imply $`|E|\lesssim L/(N A^2)`$ even using a single $`T_i`$ condition, by [Cluster Planes (5)](../cluster-planes/concentration.md#1-fixed-pieces-with-large-counts). The proof uses another upper bound to show that the centers in (1) must have near-maximal denominators. The [application](products.md) gives the corresponding result for a mixed cubic integral.

## 2. The denominators at one center

For any $`j\in\mathcal Z`$, a center accounting for $`\gtrsim N/L`$ hits has the form $`z/q`$ in lowest terms with

```math
q\lesssim h_j L,\qquad
  \left|t-\frac zq\right|\le\frac2{N h_j M},\qquad
\nu_{j,q}:=\frac1N\#\{v\in V_j:q\mid v\}\gtrsim1/L. \tag{3}
```

Indeed every such label is divisible by $`q`$, and we count multiples. The centers in all these roles agree. The sum of the two allowed distances times the product of their denominators is $`\lesssim H L^2/(NM)\le H^2/N`$ up to subpowers and hence is less than one. Also $`\sum_q\nu_{j,q}\lesssim1`$ by the divisor bound. Thus we have a common list of $`\lesssim L`$ denominators for the whole of $`E`$.

For fixed $`q`$ the portion of $`E`$ with this denominator has measure

```math
\lesssim\frac{q}{A N h_0 M}. \tag{4}
```

To see this write $`t=z/q+u/(N h_0 M)`$, $`|u|\le2`$, and fix $`i\in\mathcal R`$. The count $`T_i`$ is at most the number of hits with center different from $`z/q`$. For a fixed $`v\in V_i`$, the nonzero values of $`v z/q-n`$ over all residues $`z\bmod q`$ and integers $`n`$ are $`k/r`$, $`0\ne k\in\mathbb Z`$, with multiplicity $`q/r`$, where $`r=q/(q,v)`$. Write $`\lambda=v/(N h_0 M)`$ and $`D=\max(\lambda,1/M)`$. To satisfy

```math
|k/r+\lambda u|\le1/M
```

requires $`0<|k|\le3 rD`$. For each such $`k`$ the length in $`u`$ is $`O(1/(M D))`$. Thus the sum over the residues of the integrated count is $`O(q/M)`$ per label. Sum over labels and use the lower bound for $`T_i`$ and the Jacobian to obtain (4).

Consequently we may keep $`\gtrsim L`$ distinct denominators $`q\asymp_* h_0 L`$, still covering a subset of $`E`$ of measure $`\gtrsim L/(N A^2)`$. Indeed the upper bounds in (4) have at most $`\lesssim L`$ terms with $`q\lesssim h_0 L`$, and to reach (1) their numerators must sum to $`\gtrsim h_0 L^2`$. By (3), $`h_j\asymp_*h_0`$ throughout $`\mathcal Z`$. In every subsequent restriction to measure $`\gtrsim L/(N A^2)`$ we retain $`\gtrsim L`$ distinct denominators by (4).

## 3. The progression in the other roles

Apply [Cluster Planes Theorem 1](../cluster-planes/README.md#1-the-characterization) to the roles $`\mathcal R`$ on the retained set. We recall explicitly the part of its proof giving witnesses at the original times. We have $`h_i\asymp_*h`$ in these roles, $`h\gtrsim A`$ and a common progression with nonzero integer steps $`a_*,b`$, lengths $`I\ge J\ge1`$ and

```math
I J\asymp_*N,\qquad \max(|a_*| I,|b|J)\asymp_* N h, \tag{5}
```

proper at a dilation $`\asymp_* A`$. The lower bound in (5) uses a represented label of size $`\gtrsim N h`$. For each $`i\in\mathcal R`$ there are $`\gtrsim N`$ labels in this progression with $`y\ne0`$.

By [selection of the pieces](../cluster-planes/concentration.md#1-fixed-pieces-with-large-counts) and [lifting to a common progression](../cluster-planes/common.md#4-integer-steps-and-the-transverse-part), the fixed pieces within that progression still give the required counts after deleting one center in each of these roles, on a set of measure $`\gtrsim L/(N A^2)`$ among the retained times. The lifting proof fixes some multipliers to construct the containing progression but the inclusion of the pieces holds at all their selected times. Thus [the plane of hits](../cluster-planes/concentration.md#3-a-plane-of-hits) supplies integers $`m,r,s`$ with

```math
1\le m\lesssim L,\qquad
I|m a_* t-r|,\ J|m b t-s|\lesssim 1/A,\qquad b r-a_* s\ne0. \tag{6}
```

We may require $`m\asymp_*L`$, retaining this order of measure. For fixed $`m`$, (6) implies that $`\|m t v\|\le1/10`$ for every $`v`$ in the progression dilated by a sufficiently small subpower multiple of $`A`$ within its proper range. There are $`\asymp_* N A^2`$ such distinct integers. Their exponential sum normalized to have value one at zero has modulus at least $`1/2`$ at $`m t`$, so by Parseval the measure is $`\lesssim 1/(N A^2)`$. Thus multipliers smaller than $`L`$ divided by a sufficiently large subpower account for at most half the measure.

## 4. The longer coordinate

Write $`W=\max(1,h/h_0)`$. For the chosen center $`z/q`$ and the witnesses (6),

```math
|m a_* z/q-r|\lesssim W/(A I),\qquad
|m b z/q-s|\lesssim W/(A J). \tag{7}
```

For fixed $`q,m,z,r,s`$, the allowed values of $`u`$ have length $`\lesssim1/W`$, by (5), (6) and $`m\asymp_*L`$. We use $`0\le z<q`$ with compatible real lifts.

First suppose $`m a_* z/q-r\ne0`$. At fixed $`m,q`$ there are $`\lesssim q W/(A I)`$ pairs $`(z,r)`$ by the nonzero residue count of §2, and each allows $`\lesssim1+W/(A J)`$ choices of $`s`$. Hence with $`m`$ fixed the measure at this denominator is

```math
\lesssim\frac{q}{A N h_0 M}\frac1I
  \left(1+\frac{W}{A J}\right).
```

Sum over $`\lesssim L`$ multipliers. Relative to (4) this saves a power, since

```math
\frac LI+\frac{L W}{A I J}\lesssim
  \frac H{\sqrt N}+\frac{H^2}N.
```

Summing (4) costs $`\lesssim L/(N A^2)`$, so this case is negligible.

Thus we can take $`m a_* z/q=r`$. Since $`z`$ is a unit modulo $`q`$, we have

```math
d=(q,a_*),\qquad e=q/d,\qquad e\mid m. \tag{8}
```

Fix $`d`$ by the divisor bound at subpower cost. By (4) there are still $`\gtrsim L`$ distinct denominators, hence as many distinct $`e`$. Since $`e\lesssim L`$ and $`q\asymp_* h_0 L`$, we have $`d\asymp_* h_0`$ and $`e\asymp_* L`$. In particular each $`q`$ now permits only subpower many multipliers.

## 5. The shorter side and the axis step

Now $`m b z/q-s\ne0`$ by the nonzero determinant in (6). For fixed $`q,m`$ there are $`\lesssim q W/(A J)`$ pairs $`(z,s)`$ by (7), and each determines $`r`$. The length bound $`\lesssim1/W`$ in $`u`$ gives a total cost at $`q`$ bounded by (4) divided by $`J`$, up to subpowers. This forces $`J\lesssim1`$ and thus $`I\asymp_*N`$.

It remains to bound $`|a_*|/d`$. We have $`h\gtrsim |a_*|\ge d\asymp_*h_0`$ by (5). Set $`B=|a_*|/h_0\gtrsim1`$. Since the first error in (7) vanishes, (6) now gives $`|u|\lesssim1/B`$. Consequently the second error in (7) is $`\lesssim(1+W/B)/(A J)\lesssim W/(B A J)`$. Using this improved count of pairs $`(z,s)`$ and still using the length bound $`\lesssim1/W`$ gains a factor $`B`$ relative to the preceding paragraph. Thus $`B\lesssim1`$.

Replace $`a_*`$ by $`a=d`$, increasing the first length by $`|a_*|/d\lesssim1`$ to retain all the original coefficients after reparametrization. This preserves properness at a dilation by some $`R\asymp_* A`$. Indeed multiply each new represented integer by $`a_*/d`$ to give original coordinates $`(x,(a_*/d)y)`$ and reduce the available dilation factor by at most $`|a_*|/d`$. This proves (2) and the assertion for the roles $`\mathcal R`$.

In every role $`j\in\mathcal Z`$ and for each of the $`\gtrsim L`$ distinct $`e`$ in (8), at least $`\gtrsim N/L`$ labels are divisible by $`a e`$, by (3). A label contributes for at most subpower many $`e`$ by the divisor bound. Thus there are $`\gtrsim N`$ labels divisible by $`a`$ in each such role. Their quotients are $`\lesssim N`$ as $`a\asymp_* h_0`$. Enlarge the first length by a further subpower if necessary, reducing the permitted dilation by that factor. This completes Theorem 1.

## 6. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [checks](check.py) exercise the nonzero residue counts, the integral in (4), the alternatives in (7) and (8), and the change of the long axis step.

The result gives a necessary structure for large simultaneous counts. The unrestricted single-grid assertion and the Lonely Runner conjecture remain open.

OpenAI Codex and collaborating AI agents developed these proofs and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
