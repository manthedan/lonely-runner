# Smooth harmonics and two hit counts

[Incidence theorem](README.md#1-statement)

## 1. Fourier bound

Fix $`0<\epsilon<1/10`$, $`C>3`$, $`0<\kappa,\gamma<1`$ and $`0<\eta<\min(\epsilon,\gamma)/4`$. Take

```math
H^{5/2+\epsilon}\le N\le H^C,\quad
1\le h\le H,\quad Y=Nh,\quad H^\gamma\le M\le H.
```

Use three sets $`V_i\subset[Y/2,Y]`$ of at most $`N`$ integers each, with

```math
E(V_i)\le N^3 H^{-\kappa},\qquad
(v,w)\lesssim1\quad(v\in V_2,\ w\in V_3,\ v\ne w). \tag{11}
```

Here $`E`$ denotes additive energy, counting ordered quadruples satisfying $`x+y=z+w`$. The parenthesized pair is the positive gcd. As in the main theorem, $`\lesssim`$ allows factors $`H^{o(1)}`$. The last two lists may coincide. Put

```math
F_i(t)=\frac1N\sum_{v\in V_i}c_{i,v}e^{2\pi i vt},
  \qquad |c_{i,v}|\le1.
```

For $`i=2,3`$ take

```math
G_i(t)=\sum_m\psi_i(m/M)F_i(mt)
```

with smooth tests of fixed compact support away from zero and all fixed derivatives uniformly bounded. Define $`R_i`$ by [the ordinary rational subtraction](../wiener-cubics/residual.md#1-hypotheses). Explicitly, on

```math
t=a/q+u/(Y M),\qquad (a,q)=1,\quad
q\le h M H^\eta,\qquad |u|\le H^\eta
```

omit the labels divisible by $`q`$ from $`G_i`$. Else let $`R_i=G_i`$. The arcs are disjoint by $`h M H^{3\eta}=o(N)`$.

**Theorem 2.** There exist fixed $`\theta,\delta>0`$ for which the following holds. Take arbitrary complex $`|b_m|\le1`$ supported on $`M/2\le |m|\le2M`$ with every prime factor of $`|m|`$ at most $`H^\theta`$. Write

```math
G_*(t)=\sum_m b_m F_1(mt).
```

Then

```math
\int |G_* R_2 R_3|\ll H^{-\delta} M/N. \tag{12}
```

This assertion holds along every sequence satisfying (11), with the choice of $`\theta,\delta`$ depending only on the fixed parameters. Equivalently we may impose $`(v,w)\le H^\theta`$ there after decreasing $`\theta`$. All implied estimates use uniform smoothness bounds.

We emphasize that the smoothness restriction on the integer factorization occurs only in $`G_*`$. The estimate includes arbitrarily high values of all three factors. Neither a Wiener norm bound nor a restriction $`M^3\ll N`$ is imposed.

## 2. A version with extra incidence

First record a second form of [Theorem 1](README.md#1-statement). At the same scales take arbitrary $`\asymp_* K`$ samples spaced by $`\gtrsim1/X`$, omitting hypothesis (2). For each $`t`$ let $`\gtrsim\ell`$ different positive $`m\asymp_* M`$ with the same prime factor bound send $`t`$ into the indicated collection $`\mathcal B`$ of intervals.

In this version allow $`M\lesssim\sqrt{\overline K}`$ for any $`K\le\overline K\le H^C`$ with $`\overline K^3/X^2\le H^{-\epsilon}`$. We claim that for fixed $`\alpha>0`$ the stronger interval bound

```math
\#\mathcal B\lesssim H^{-\alpha} K\ell^2/M^2 \tag{13}
```

is impossible.

To see this, in the selection of [§2](README.md#2-choosing-one-factor-to-repeat) we get $`\prod_i L_i U_i\gtrsim H^\alpha M^2`$. Hence some $`L_i`$ grows by a fixed power, since $`U_i\lesssim D_i^2`$. At the first layer attaining the maximal cumulative exponent,

```math
A B\gtrsim H^\alpha G^2.
```

Apply the same proof through (10) with $`\overline K`$ in place of $`K`$ just for choosing $`D_*`$ in (6). It gives $`\gtrsim H^\alpha K D_*^2`$ distinct records. Ranks one and three still cost negligibly, because $`K\le\overline K`$. For rank two the [unconditional occupancy bound](../assigned-angles/aggregate.md#6-large-individual-terms-on-a-small-set) applies at these scales. More precisely for $`1\le P\lesssim K`$ the bound corresponding to (2) is $`\sum_{e\le P} b_e(P)^2\lesssim K P`$. Indeed the cited argument gives $`\sum_{q\asymp Q} n_q(U)^2\lesssim K Q U`$ for the reduced denominators there when $`Q U\lesssim K`$. Use [Joint Paths §2](../joint-large-values/paths.md#2-repeated-multiplier-choices) to sum over divisors, with subpower losses. The input needed for unconditional occupancy is $`K^3/X^2`$ saving a power, along with spacing and polynomial sizes.

The last estimate of [§7](README.md#7-endpoints) now gives $`\lesssim R_0 K P`$ endpoint pairs instead of the required $`\gtrsim H^\alpha R_0 K P`$ at the selected band. This proves the claim, including when $`\ell`$ is subpower.

## 3. A recursive obstruction

We keep $`H,N,h,Y,V_i,F_1`$ from §1 but now allow a variable real length $`1\le M\le H`$. For $`t`$ on the circle use a real lift and let $`T_i(t;M)`$ count the hits

```math
|vt-n|\le1/M,\qquad v\in V_i,\ n\in\mathbb Z,
```

after removal of one most populated center $`n/v`$. A change of lift gives the same count. For any set $`\mathcal M`$ of nonzero integers $`|m|\asymp_* M`$ write

```math
J(t;\mathcal M)=\sum_{m\in\mathcal M}|F_1(mt)|.
```

We use only $`\mathcal M`$ for which every prime factor of every $`|m|`$ is $`\lesssim1`$, uniformly as $`H\to\infty`$.

**Lemma 3.** There is no sequence with $`A_2,A_3\to\infty`$, $`1\lesssim B\lesssim M`$, and a measurable set $`E`$ satisfying

```math
|E|\gtrsim\frac{M/N}{A_2 A_3 B},\qquad
T_i(t;M)\ge A_i N/M\quad(i=2,3),\qquad
J(t;\mathcal M)\gtrsim B\quad (t\in E). \tag{14}
```

Suppose a sequence as in (14) exists. We can achieve the minimum possible limiting exponent of $`M`$ to base $`H`$. For clarity take the infimum over all violating sequences along which this exponent converges. Choosing one sufficiently late term from each of a sequence approaching the infimum realizes it, as all subpower bounds permit diagonalization. Require $`H`$ to tend to infinity and both $`A_i`$ to tend to infinity as well. Pass to further subsequences for all other limiting exponents. We have $`A_i\le 3M`$ by counting hits at each label, so the exponents are bounded. The minimum exponent is positive. Otherwise some $`m`$ gives $`|F_1(mt)|\gtrsim1`$ on a set of measure $`\gtrsim1/N`$ by pigeonholing, contradicting

```math
\int |F_1|^4\le E(V_1)/N^4\le H^{-\kappa}/N. \tag{15}
```

By symmetry assume $`A_2\ge A_3`$. The [raw tail estimate](../raw-center-tail/tail.md#1-statement) gives

```math
|E|\lesssim (M/N)/A_2^3,\qquad
B\gtrsim A_2^2/A_3. \tag{16}
```

Indeed the mean of the raw count is at most $`2N/M`$ and the threshold exceeds it by a factor tending to infinity. If the event is nonempty the list is nonempty, so all logarithmic factors cost subpowers, and the estimate holds with arbitrarily small power losses.

### A shorter length when both counts are large

Assume $`A_3`$ grows by a positive power. Choose a subpower $`C_1\to\infty`$ dominating the cross gcd bound in (11) by a factor tending to infinity, and larger than $`M/\min_{m\in\mathcal M}|m|`$ times ten. For each $`m`$ choose one positive divisor $`d`$ with

```math
d\asymp_* A_3,\qquad d\le A_3/C_1.
```

Indeed multiply its prime factors in order until the next would exceed the upper bound, using $`|m|\ge A_3/C_1`$. The final shortfall is at most a subpower by the hypothesis on prime factors.

Use a common dyadic band $`D\le d<2D`$ and a common threshold on

```math
\sum_{m:\ d\ {\mathrm{chosen}}} |F_1(mt)|.
```

More precisely, on a subset $`E_0`$ of $`E`$ with $`|E_0|\gtrsim|E|`$ one can choose $`l`$ distinct divisors $`d`$ in that band per point whose displayed sums are all $`\gtrsim B/l`$, with $`1\le l\le2D`$. To obtain it group by the sizes of those sums, ignoring values below $`H^{-3}`$, then pigeonhole the band, size and dyadic multiplicity and round down. Further,

```math
B'=B/l\gtrsim1,\qquad B'\lesssim M'=M/(2D),
```

by (16) and by the number of possible $`m`$ per $`d`$.

Use the projected angle $`s=d t\bmod1`$ and projected length $`M'`$. It is at least $`C_1/6`$ since $`A_3\le3M`$. For

```math
\mathcal M'=\{m/d:D\le d<2D
\text{ chosen for }m\}
```

we have $`J(s;\mathcal M')\gtrsim B'`$ at every such image. Indeed only one $`d`$ is needed at a time, and division is injective for that $`d`$.

For fixed $`s`$ use $`t=(s+j)/d`$ with $`0\le j<d`$. The images of the hits are

```math
(v,n)\mapsto(v,dn-jv).
```

They are hits at $`s`$ and length $`M'`$, preserving distinctness and equality of centers. Each projected count after one center removal is at least $`A_i N/M`$, so exceeds $`N/M'`$ by factors tending to infinity. Use dyadic bands

```math
T_i(s;M')\asymp A_i' N/M'
```

on the image. Thus $`A_i'\to\infty`$. Let $`\mathcal E(s)`$ count incoming pairs $`(d,j)`$ with a selected $`d`$ at $`t\in E_0`$. The change of variables gives $`\int\mathcal E\ge D l |E_0|`$, so we can fix the two bands retaining

```math
\int_{E'}\mathcal E\gtrsim D l |E| \tag{17}
```

on their set $`E'`$ of image points.

We claim the pointwise bound

```math
\mathcal E(s)\lesssim D^2
  \frac{A_2' A_3'}{A_2 A_3}. \tag{18}
```

At each image point remove one most populated center in each list. For every incoming pair $`(d,j)`$ we still have at least $`A_i N/M`$ images in role $`i`$, since the removal meets at most one original center for that pair.

No two hits in different roles at the projected angle with different labels can share a center. Otherwise this center has reduced denominator at most their gcd, hence $`o(M')`$ by (11) and the choice of $`C_1`$. Every center here has distance $`\le2/(Y M')`$ from $`s`$. A distinct center at denominator $`\le Y`$ cannot be so close to the shared one, contradicting the positive counts after deletion. Equal labels across roles cost at most one partner per hit since $`M'>2`$, negligible at the stated thresholds.

Consequently every incoming pair contributes $`\gg A_2 A_3 N^2/M^2`$ pairs of projected hits with different labels and different centers. Fix any such pair, writing its entries as $`(v,n_v),(w,n_w)`$. Necessarily

```math
d\mid v n_w-w n_v,\qquad
j v\equiv-n_v,\quad j w\equiv-n_w\pmod d.
```

The determinant is nonzero and polynomially bounded, so $`d`$ has $`\lesssim1`$ possibilities by the divisor bound. There are at most $`(v,w,d)\lesssim1`$ choices of $`j`$ for each. The original hits are then fixed. Counting all projected hit pairs after removal gives

```math
\mathcal E(s) A_2 A_3 N^2/M^2
  \lesssim A_2' A_3' N^2/(M')^2.
```

This proves (18).

Combining (17) and (18) gives

```math
|E'|\gtrsim
  \frac{M'/N}{A_2' A_3' B'}.
```

Thus (14) holds for the projected set with length $`M'`$ and multiplier family $`\mathcal M'`$. The new limiting exponent of the length is strictly smaller, since $`D\asymp_* A_3`$. This contradicts minimality.

### One count of subpower amplitude

It remains to treat $`A_3\lesssim1`$. On a subset $`E_1\subseteq E`$ of measure $`\gtrsim|E|`$, fix an integer $`1\le\ell\lesssim M`$ so every point has $`\ell`$ distinct multipliers of the same fixed sign with

```math
|F_1(mt)|\gtrsim B/\ell.
```

As before, ignore values below $`H^{-3}`$, group dyadically and pigeonhole. Reflect $`F_1`$ if necessary so the multipliers are positive. Partition the circle into cells of lengths comparable to $`1/Y`$. The sum of squared suprema of $`|F_1|`$ over these cells is $`O(h)`$ by Parseval for $`F_1,F_1'/Y`$ and the fundamental theorem of calculus. Thus the values singled out lie in $`\lesssim h\ell^2/B^2`$ cells. Set

```math
X=Y M,\qquad K_0=h M^2,\qquad
K=\max(1,K_0/(A_2 A_3 B)).
```

One has $`K_0^3/X^2=h M^4/N^2\le H^{-2\epsilon}`$, and $`K\lesssim K_0`$. We can select $`\asymp_* K`$ samples in $`E_1`$ spaced by at least $`1/X`$ by the measure lower bound (or take one point).

If $`B`$ or $`A_2`$ has positive exponent then $`B/(A_2 A_3)`$ has positive exponent by (16). Consequently, for some $`\alpha>0`$,

```math
h\ell^2/B^2\lesssim H^{-\alpha} K\ell^2/M^2.
```

This is impossible by §2 with $`\overline K=\max(K_0,K)`$, since all multipliers in use have only subpower prime factors.

It remains that $`A_2,A_3,B\asymp_*1`$. Then $`K\asymp_* K_0`$ and $`|E_1|\gtrsim M/N`$. We will choose the samples so that (2) holds.

Indeed apply [Joint Assignments §§2–5](../joint-large-values/assignments.md#2-assignments), second case, to $`E_1`$ with the **unweighted** list $`V_2`$ and $`L=L_*=M`$ there. This use requires only the following inputs.

* The length $`M`$ grows by a fixed power, with $`X=YM,\ K_0=hM^2`$. There is no translated progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels. Otherwise the sums of pairs inside that progression take $`\lesssim N`$ values, contradicting (11) by Cauchy–Schwarz.
* Every point has at least $`A_2 N/M`$ hits after removal of a most populated center, with $`A_2\to\infty`$. In particular in their (6) at least this many survive on the retained labels for subpower offsets. No multiplier information on the set producing these hits is needed there.

Thus rational assignments as defined there are impossible even on subsets of $`E_1`$ of measure $`\gtrsim M/N`$. Apply the first sampling argument of [Joint Paths §§1–2](../joint-large-values/paths.md#1-separated-samples-and-occupancy). To spell out the size requirement, (7) of Joint Assignments holds on $`E_1`$ with all labels of $`V_2`$ by the second bullet and Poisson summation. The sum of its squared suprema over cells at resolution $`1/X`$ is $`\lesssim K_0`$ by Parseval, the divisor bound on the multiplicity of a nonzero $`mv`$, and the same argument with one derivative. Hence we can keep $`\asymp_* K_0`$ separated samples with $`\gtrsim1/X`$ of $`E_1`$ in each cell. An assignment extends to those portions, changing offsets by $`O(1)`$. The thinning in Joint Paths (11) and divisor summation there now give (2).

As $`B\asymp_*1`$, the interval count $`\lesssim h\ell^2`$ suffices for [Theorem 1](README.md#1-statement). Therefore $`\ell\lesssim1`$. Each output cell in use receives $`\lesssim M^2`$ samples by counting the $`m`$ inverse branches for each $`m`$ and using separation. Hence $`\gtrsim h`$ cells contain a value of $`|F_1|`$ of size $`\gtrsim1`$. By $`|F_1'|\ll Y`$ each contributes an interval of length $`\gtrsim1/Y`$ retaining such a value, with bounded overlap. This contradicts (15), proving Lemma 3.

## 4. Bounded levels for a residual

We record a variant at the scales of §1. There is no measurable set $`E`$ of measure $`\gtrsim M/N`$ on which

```math
|R_2|\gtrsim1,\qquad J(t;\mathcal M)\gtrsim1,
```

where $`\mathcal M`$ is as in Lemma 3. Indeed choose $`E_1`$, a sign, and $`\ell`$ as in the last case with $`B=1`$. To select samples satisfying (2), apply [Wiener Residual §§3–4](../wiener-cubics/residual.md#3-rational-assignments) to $`E_1`$ and $`V_2`$ up to and including the occupancy estimate, again summing over divisors as in Joint Paths. Those steps use (11) through the translated progression exclusion, $`M`$ growing by a fixed power, $`K_0^3/X^2`$ saving a power and the indicated lower bound for $`|R_2|`$. No Wiener bound is used in them. The rest of the proof, starting from Theorem 1 with the same interval count, is identical.

## 5. Proof of Theorem 2

It suffices to rule out

```math
\int |G_* R_2 R_3|\gtrsim M/N
```

on any sequence where the prime factors of the multipliers in $`G_*`$ and the indicated gcds are subpower. Indeed otherwise choose violating data for $`\theta,\delta\downarrow0`$ along a diagonal. For a common fixed support, even if distinct smoothness bounds are used in this diagonal argument, choose $`H`$ large enough that all derivative bounds through order $`j`$ are $`\le H^{1/j}`$ at stage $`j`$. Dividing both tests by that factor then gives uniform bounds for every fixed order with only subpower loss in the lower bound.

Parseval and the divisor bound give $`\int |G_*|^2\lesssim M/N`$. The [ordinary residual estimates](../raw-center-tail/fourier.md#1-the-subtraction), with scale parameter between $`4\eta`$ and $`\min(\gamma,\epsilon)`$, give

```math
\int(|R_i|^2+|R_i|^3)\lesssim M/N.
```

We may discard values below $`H^{-1}`$ in any role by Cauchy–Schwarz on the other two. The remaining magnitudes are $`O(M)`$. Take dyadic levels $`B,A_2,A_3`$ of the three factors respectively on a measurable set of measure $`\gtrsim (M/N)/(B A_2 A_3)`$, taking $`A_2\ge A_3`$ by symmetry. Each level is $`\gtrsim1`$, again by Cauchy–Schwarz on the other factors. Pass to subsequences with limiting exponents. The second moment for $`G_*`$ and the third for $`R_2`$ give

```math
B\lesssim A_2 A_3,\qquad A_2^2\lesssim B A_3.
```

Let $`\mathcal M`$ be the support of $`b_m`$, giving $`J(t;\mathcal M)\ge |G_*(t)|`$. If $`A_3`$ is subpower, all levels are subpower by the two inequalities. This is impossible by §4.

Thus both $`A_i`$ grow by positive powers. Then for some $`C_2\to\infty`$ of subpower size

```math
T_i(t;M/C_2)\gg A_i N/M
```

throughout the selected set. Indeed use [the Poisson estimate](../wiener-cubics/residual.md#2-large-and-small-amplitudes) for each label in $`R_i`$. Individual contributions are $`O(M/N)`$ and the total at $`\|vt\|> C_2/M`$ is $`O_j(M C_2^{-j})`$ for each fixed $`j`$, made negligible by taking $`j\to\infty`$ sufficiently slowly with a corresponding choice of $`C_2`$. If one center contained at least half the resulting hits it would have denominator $`\ll h M/A_i`$ by counting multiples, and lie within $`2C_2/(Y M)`$ of $`t`$. Its labels would already be omitted in $`R_i`$. Restoring omitted labels before removing one most populated center cannot decrease the remaining hit count.

Now apply Lemma 3 with length $`M/C_2`$ and amplitudes $`c A_i/C_2`$ for a sufficiently small fixed $`c>0`$, keeping $`B,\mathcal M`$. All comparisons in (14) allow subpower factors except the actual hit thresholds, just verified. This contradiction proves Theorem 2.
