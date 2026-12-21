# Prime paths after projection along three grid steps

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We extend the [bounded Fourier level integral](../assigned-angles/endpoint.md#1-statement) when each list has a known divisor. The gain uses their least common multiple, including when two steps have large common factors.

## 1. Statement

Use the notation and hypotheses of [Assignment §1](../assigned-angles/assignment.md#1-data) on the pairs of positions $`(1,2),(1,3)`$. Thus $`H\to\infty`$, $`H^{2+\epsilon}\le N\le H^C`$, $`1\le h\le H`$, $`H^\epsilon\le M\le H`$, where $`0<\epsilon<1`$ and $`C>2+\epsilon`$ are fixed, and $`\lesssim`$ allows factors $`H^{o(1)}`$ with corresponding comparisons $`\gtrsim,\asymp_*`$. Put

```math
Y=Nh,\qquad X=YM,\qquad K=hM^2,\qquad \mu=M/N.
```

The three lists $`V_i`$ have at most $`N`$ distinct integers each in $`[Y/2,Y]`$. For fixed $`0<\kappa<1`$ require

* no translated arithmetic progression of length at most $`N H^\kappa`$ contains $`N H^{-\kappa}`$ or more elements from any one list,
* $`\gcd(v,w)\le h H^{-\kappa}`$ for $`v\in V_1`$, $`w\in V_2\cup V_3`$.

Take positive integers $`d_i`$ dividing every element of $`V_i`$ and put $`D=\operatorname{lcm}(d_1,d_2,d_3)`$. Assume

```math
h M^4\le D N^2 H^{-\epsilon}. \tag{1}
```

For fixed complex coefficients $`|c_{i,v}|\lesssim1`$ and smooth tests $`\psi_i`$ with uniformly bounded derivatives of every fixed order, supported in a fixed compact set away from zero, write

```math
G_i(t)=\frac1N\sum_{v\in V_i}c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/M)e^{2\pi i m v t}.
```

Take a sufficiently small fixed $`\gamma>0`$ depending on $`\epsilon,C,\kappa`$. Use $`P=H^{\gamma+o(1)}`$, primes $`P\le p\le2P`$ and fixed $`|\alpha_p|\le1`$. Let $`D_p`$ be $`G_1`$ restricted to $`p\mid m`$, and $`Z_{i,p}`$ be $`G_i`$ restricted to $`p\mid m v`$ for $`i=2,3`$. Put

```math
\mathcal K=\sum_p\alpha_p D_p(G_2 G_3-Z_{2,p}Z_{3,p}).
```

**Theorem 1.** For some fixed $`\eta>0`$ let $`\mathcal L`$ be the set of angles at which

```math
|G_2|,\ |G_3|,\ |D_p|,\ |Z_{2,p}|,\ |Z_{3,p}|\le H^\eta
  \qquad\text{for every }p.
```

Then

```math
\int_{\mathcal L}|\mathcal K|\ll H^{-\eta}\mu. \tag{2}
```

For example when $`h=M=H`$ and the three steps are pairwise coprime with each $`d_i\gg H/N^{1/3}`$, condition (1) holds at large $`H`$ after decreasing $`\epsilon`$ if necessary. The theorem leaves the contribution outside $`\mathcal L`$ open.

## 2. Estimates before projection

Suppose the conclusion fails. By diagonalization use a sequence of caps $`\lesssim1`$ defining $`\mathcal L`$ such that its integral in (2) is $`\gtrsim\mu`$. Take nonempty lists, so $`D`$ is polynomial in $`H`$. Omit the primes dividing $`D`$ from here on. This preserves the lower bound, by the estimates below. There are only $`O(1)`$ such primes.

Write $`A=\sum_p\alpha_p D_p`$. We have

```math
\int\left(|A|^2+\sum_p |D_p|^2
  +\sum_{i=2,3}\Big(|G_i|^2+\sum_p|Z_{i,p}|^2\Big)\right)
  \lesssim\mu,\qquad
\int|D_p|^2\lesssim\mu/P. \tag{3}
```

These follow from Parseval and the divisor bound as in [Endpoint §2](../assigned-angles/endpoint.md#2-large-individual-terms), with or without the omitted primes. Each omitted term costs $`\lesssim\mu/\sqrt P`$ by Cauchy and the caps.

For $`i=2,3`$ and **any** subpower threshold $`\tau\asymp_*1`$, we have

```math
\sum_p \int_{\mathcal L\cap\{|D_p|\ge\tau\}}
|D_p(G_i-Z_{i,p})|\ll \mu H^{-c} \tag{4}
```

for some fixed $`c>0`$. Use [Individual Theorem 3](../assigned-angles/individual.md#1-statement) on the region where $`|G_i-Z_{i,p}|`$ exceeds that theorem's threshold, and (3) with $`|D_p|\le\tau^{-1}|D_p|^2`$ elsewhere on the indicated set. No use of (1) is needed in (3) or (4).

## 3. Joint events on the fibers

Put

```math
x=D t\bmod1,\qquad X_0=X/D,\qquad K_0=K/D,\qquad
K_0/X_0=\mu,\quad K_0^3/X_0^2\le H^{-\epsilon}. \tag{5}
```

At each $`x`$ average uniformly over $`t=(x+j)/D`$, $`j`$ modulo $`D`$. Assign each maximal prime power in $`D`$ to one $`i`$ for which it divides $`d_i`$. This factors $`j`$ into three independent coordinates by the Chinese remainder theorem. Each expression at position $`i`$ in (3) ignores its own coordinate, since changing just that coordinate changes $`t`$ by a multiple of $`1/d_i`$.

For an event contained in three separate position tests, denote the fractions of lifts satisfying the event and each test by $`m(x)`$ and $`m_i(x)`$. Then

```math
m\le(m_1 m_2 m_3)^{1/2},\qquad
\int m^{2/3}\le\prod_{i=1}^3(\int m_i)^{1/3}. \tag{6}
```

For the first assertion apply Cauchy in coordinate one to tests two and three and then Cauchy in the other two coordinates against test one. The second follows by Hölder. These bounds also apply with a common extra variable $`p`$ and counting measure in that variable. In particular if $`\int m\gtrsim\mu`$ and $`\int m_i\lesssim\mu`$, one can restrict to base points with $`m\gtrsim1`$ retaining a base measure $`\gtrsim\mu`$. This follows by charging the smaller $`m`$ by $`m^{2/3}`$ times a sufficiently small subpower.

We will use two bin estimates. First, over cells of length comparable to $`1/X`$ the sum of squared suprema of $`G_2`$ is $`\lesssim K`$. Second, write

```math
D_p(t)=T(p/P,pt),\quad
T(\alpha,s)=\frac1N\sum_{v\in V_1}c_{1,v}
\sum_{n\in\mathbb Z}\psi_1(\alpha n P/M)e^{2\pi i n v s}.
```

Over short bins of length comparable to $`P/X`$ in $`s`$, the sum of squared suprema over each bin and $`1\le\alpha\le2`$ is $`\lesssim K/P^2`$. Both follow from [Individual §2](../assigned-angles/individual.md#2-shorter-sums).

If $`|G_2|\gtrsim1`$ on a fraction $`\gtrsim1`$ of lifts at one $`x`$, the number of cells reached is $`\gtrsim\min(D,X)`$. Thus $`D\lesssim K`$ and $`K_0\gtrsim1`$, since $`K/X=\mu`$ saves a power. Likewise if $`|D_p|\gtrsim1`$ on that fraction for any one $`x,p`$, the values $`pt`$ on all lifts run bijectively over the lifts of $`px`$. Hence $`\min(D,X/P)\lesssim K/P^2`$ and $`K_0\gtrsim P^2`$. In either case $`X_0`$ is large by a fixed power, enough to form partitions at the corresponding projected resolutions. We can choose full cells or bins to be the $`D`$ lifts of projected ones of lengths comparable to $`1/X_0`$ or $`P/X_0`$ respectively.

## 4. No concentration on a small set

For each fixed $`\beta>0`$, no $`E\subset\mathcal L`$ of measure $`\le\mu H^{-\beta}`$ can support integral $`\gtrsim\mu`$ of $`|\mathcal K|`$. Otherwise $`A G_2 G_3`$ costs $`\lesssim \mu H^{-\beta/2}`$ there by (3), so

```math
\sum_p\int_E |D_p Z_{2,p}Z_{3,p}|\gtrsim \mu.
```

We may require all three factors to have absolute value $`\gtrsim1`$, by Cauchy on the other two in (3). The resulting joint event has measure $`\gtrsim\mu`$ by the caps and the three separate tests have measures $`\lesssim\mu`$. Use (6) with $`p`$ included. We get measure $`\gtrsim\mu`$ of $`(x,p)`$ with a fraction $`\gtrsim1`$ of lifts jointly retained, so $`K_0\gtrsim P^2`$. All such $`x`$ lie in a set of measure $`\lesssim\mu H^{-\beta}`$ by the lift density of $`E`$, independently of $`p`$.

Take a dyadic number $`\ell\gtrsim H^\beta`$ of such primes per $`x`$ on a subset of measure $`\gtrsim\mu/\ell`$, choosing exactly $`\ell`$ primes per point after rounding. Select $`\asymp_* K'`$ representatives spaced by $`\gg1/X_0`$, where $`K'=K_0/\ell`$. Draw edges labeled by the chosen primes to bins containing $`px`$ at length comparable to $`P/X_0`$. Each used bin has a fraction $`\gtrsim1`$ of its $`D`$ full lifts meeting $`|T|\gtrsim1`$ at some parameter. By §3 the number of used bins is $`\lesssim K_0/P^2`$.

This is impossible by the path count in [Aggregate §6](../assigned-angles/aggregate.md#6-large-individual-terms-on-a-small-set) at scales $`(K_0,X_0)`$. Indeed pruning preserves a fixed fraction of edges and gives degrees $`\gtrsim\ell,\gtrsim P^2`$ on the two sides, using its proof with subpower losses in place of $`H^{2a}`$. For clarity choose a fixed $`m`$ after subselection such that

```math
H^{\epsilon/20}\sqrt{K_0}\le P^m
  \le H^{\epsilon/10}\sqrt{K_0} \tag{7}
```

with $`\gamma<\epsilon/100`$. For this choice $`K_0/P^{2m}`$, $`P^{2m}/X_0`$ and $`K_0 P^m/X_0`$ save powers by (5). These are precisely the comparisons used in the path count along with $`(K')^3/X_0^2`$ saving a power for arbitrary representatives. The $`m`$ double steps yield $`\gtrsim K'P^{2m}\ell^m`$ records, versus the upper bound $`\lesssim K'P^{2m}`$. This proves the assertion.

## 5. Many small terms at the same points

We give details of the order of the thresholds since the path argument will only need the number of primes per point to tend to infinity. Let $`b\to\infty`$ be subpower, with $`b\ge\log^2 H`$, such that the caps are at most $`b`$, the integral on $`\mathcal L`$ is at least $`\mu/b`$ after §2's omission, and the first bound in (3) is at most $`b\mu`$.

Put $`\lambda=b^{-5}`$ and require $`|G_2|,|G_3|\ge\lambda`$. The loss in the integral is $`o(\mu/b)`$. For example where $`|G_2|<\lambda`$, the cost of $`A G_2 G_3`$ is at most $`\lambda b\mu`$. In the terms with $`Z_{2,p}Z_{3,p}`$, when $`|D_p|<\lambda`$ use (3) on the two $`Z`$ factors. For $`|D_p|\ge\lambda`$ replace $`Z_{2,p}`$ by $`G_2`$ at negligible cost via (4) with the other factor capped, then use (3) on $`D_p,Z_{3,p}`$. The same argument applies to $`|G_3|<\lambda`$.

The resulting set has measure at most $`b^{11}\mu`$. Require also $`|\mathcal K|\ge b^{-20}`$ at cost $`o(\mu/b)`$ in the integral. By §4 the new set has measure $`\gtrsim\mu`$.

Now use $`\tau=b^{-80}`$ and

```math
S=\sum_{p:\ |D_p|<\tau}\alpha_p D_p.
```

On $`\mathcal L`$,

```math
\int_{\mathcal L}|\mathcal K-S G_2 G_3|
  \ll \mu H^{-c/2}+\tau b\mu.
```

Indeed for the terms outside $`S`$ use (4) and the bounded factors, expanding the difference of products, and for the small terms use (3). The integral on the set where $`|\mathcal K|\ge b^{-20}`$ and $`|S G_2 G_3|<b^{-20}/2`$ is bounded by twice this error for $`|\mathcal K|`$. Thus by §4 again we can require $`|S|\ge b^{-22}/2`$ retaining measure $`\gtrsim\mu`$. By (3) we can also require at most $`P^{1/2}`$ primes with $`|D_p|\ge\tau`$.

Separate dyadic sizes of $`|D_p|`$ below $`\tau`$ and above $`H^{-10}`$ at each such point. Some band has sum of magnitudes at least $`b^{-24}`$ for all large $`H`$. By a dyadic choice in the count, we may keep a set of measure $`\gtrsim\mu`$ with exactly $`\ell`$ chosen primes per point satisfying

```math
|D_p|\gtrsim 1/\ell,\qquad \ell\to\infty.
```

In fact before rounding there are at least $`b^{56}`$ choices.

This final event is contained in three separate tests of measure $`\lesssim\mu`$. At positions two and three use the thresholds $`\lambda`$. At position one use the lower bound for $`|S|`$, since $`|S|\le|A|+\tau^{-1}\sum_p|D_p|^2`$. Thus (6) gives base measure $`\gtrsim\mu`$ with a fraction $`\gtrsim1`$ of good lifts at every retained $`x`$. Here and below good lifts satisfy the final event, including the restriction on the number of deleted terms.

## 6. Representatives and denominator assignments

By §3 we have $`K_0\gtrsim1`$ and only $`\lesssim K_0`$ cells of size comparable to $`1/X_0`$ meeting the retained base set, by counting their lifted cells on which $`|G_2|\ge\lambda`$ somewhere. If $`K_0`$ is subpower we can replace it by $`\max(K_0,1)`$ in the path estimates at subpower cost. Choose $`\asymp_*K_0`$ separated representatives $`x`$ from cells with retained base measure $`\gtrsim1/X_0`$ each. In every such cell the good lifts occupy ordinary time measure $`\gtrsim1/X_0`$ in total.

Suppose $`\gtrsim K_0`$ of these representatives admit assignments as in Assignment (2) with $`K,X`$ replaced by $`K_0,X_0`$, using denominators $`q\asymp Q`$ and offsets of magnitude $`\asymp_* U`$ with the bounded band allowed. Thus $`Q U\lesssim K_0`$ and the number of denominators is $`\lesssim K_0/(Q U)`$. Pass to all good lifts over the retained base portions of the corresponding cells. Their ordinary time measure is $`\gtrsim\mu`$. The lifted representations are

```math
t=\frac{a+j q}{q D}+\frac{u+O(1)}X.
```

On reduction the denominators are $`qD/g`$ with $`g\mid D`$, since $`(a,q)=1`$. Fix $`g`$ at subpower cost by divisor counting. The number of denominators remains at most $`\lesssim K/((Q D/g)U)`$, and $`(Q D/g)U\lesssim K`$. We now have the assignments in the original variables. The second test is $`G_2`$. For the weighted first test use $`S`$, removing primes dividing the reduced denominator at cost $`O(\tau)`$ since only boundedly many such primes occur and only small terms remain. Primes dividing $`D`$ may be given coefficient zero from the start. There are at most $`P^{1/2}`$ other deletions. These two tests contradict [Assignment Theorem 2](../assigned-angles/assignment.md#1-data).

We can therefore apply the deletions and common denominator count of [Aggregate §§2–3](../assigned-angles/aggregate.md#2-representatives) at $`(K_0,X_0)`$. They require exactly this exclusion, spacing, polynomial scales and the savings in (5). Keep the remaining $`\asymp_*K_0`$ representatives.

## 7. Paths with weights on the edges

Connect each remaining $`x`$ to the projected short bin containing $`px`$ by an edge labeled $`p`$. Use the fraction of its good lifts choosing this prime as edge weight, normalized by the number of good lifts. Omit zero weights. Each left weighted degree is $`\ell`$ and each edge weight is at most one.

Write $`r_B`$ for the fraction of the $`D`$ full bins above a projected bin $`B`$ that reach the threshold $`\gtrsim1/\ell`$ of §5 for $`|T|`$ at some parameter. Take the same threshold throughout. By §3,

```math
\sum_B r_B\lesssim K_0\ell^2/P^2,\qquad
w(x,p)\lesssim r_B\quad(px\in B).
```

The second bound uses that multiplication by $`p`$ permutes the lifts and the good lifts have density $`\gtrsim1`$ at each representative.

Prune left vertices with weighted degree below $`\ell/4`$ and right vertices with weighted degree below $`r_B P^2/(\ell L_0)`$, with a sufficiently large subpower $`L_0`$. Charging each deleted edge only once, the sum of both classes of thresholds is less than half the total mass. We are left with $`\gtrsim K_0`$ left vertices, ordinary degrees at least $`\ell/4`$ on the left and $`\gtrsim P^2/\ell`$ on the right.

Apply the path and endpoint arguments of [Aggregate §§4–5](../assigned-angles/aggregate.md#4-the-prime-graph) with these degrees, (7) and §6. The ordinary degrees give $`\gtrsim K_0 P^{2m}`$ paths. In particular the fresh forward label rule costs only $`O(m)`$ choices per step, affordable since $`\ell\to\infty`$. The reverse exclusions cost $`O(m)`$ choices by spacing and the reverse degree is $`\gtrsim P`$. All multiplicities in recovering the paths remain subpower by (5) and (7).

Ranks one and three save powers by (7) and (5). Rank two saves a power by the common denominator count from §6 and $`P^{2m}/X_0`$ saving a power. This contradicts the number of paths and proves (2).

## 8. Checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 1,728 step triples and 532,260 individual invariances. It tests all 4,096 triples of events on pairs of binary coordinates, 115,584 lifted fractions, 20,224 permutations and 61,368 weighted edges in small models. These diagnostics check finite identities. Verification of the analytic estimates requires the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
