# A weighted lift at arbitrary scales

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ have at most $`N`$ distinct positive integers for fixed $`C`$. Suppose $`p_N(V)\to0`$, with $`p_N`$ the measure of the times missed by the phase tests $`\|vt\|\le 1/N`$. Let $`X\to\infty`$ be arbitrary and

```math
\#\{v\in V:\|v\theta\|>1/(NX)\}\le(1/2-\epsilon)N \tag{1}
```

with fixed $`\epsilon>0`$. Call a row near if it passes the indicated tolerance. We seek a rational $`\rho`$ and a sublist $`W`$ still almost covering such that

```math
v\rho=\operatorname{round}(v\theta)\quad(v\in W\text{ near}). \tag{2}
```

We obtain below a necessary condition for failure in terms of projected profiles on a two-torus, and prove (2) in some cases. We may decrease $`X`$ to ensure $`X=N^{o(1)}`$, since this only increases the set of equalities required in (2).

## 1. Preparing the rational directions

Take $`P\to\infty`$ so slowly that $`\exp(3P^3)\le X^{1/100}`$. To each $`v`$ assign the rational approximant to $`v\theta`$ with denominator at most $`N^{1/10}`$ and error at most $`N^{-9/10}`$, when it exists. Uniqueness follows by spacing. Write $`q_0(v)`$ for its denominator. Take $`T\in[P^2,2P^2]`$ such that only $`o(N)`$ assigned rows satisfy

```math
T< \nu_p(q_0(v))\log p\le T+6\log P
  \quad\text{for some }p\le P.
```

This follows by averaging since each assigned row excludes a fraction $`O(\log P/P)`$ of the interval. Remove these rows. Put

```math
D=\prod_{p\le P}p^{\lfloor T/\log p\rfloor},\qquad
\vartheta=D\theta.
```

Now assign the unique rational $`r`$ with $`\operatorname{den}(vr)\le N^{1/20}`$ and $`|v(\vartheta-r)|\le N^{-1+1/20}`$ when available. Dividing by $`D\le X^{1/100}`$ gives the original approximant to $`v\theta`$. Consequently the new denominator $`q_v=\operatorname{den}(vr)`$ satisfies

```math
p\mid q_v,\quad p\le P\quad\Longrightarrow\quad
p^{\nu_p(q_v)}>P^6. \tag{3}
```

In particular $`q_v=1`$ or $`q_v>P`$.

Choose $`H`$ from the integers $`\lfloor X^{1/2}P^{4j}\rfloor`$ for $`1\le j\le J`$, where $`J\to\infty`$ so slowly that $`H\le X^{3/4}`$. At one choice only $`o(N)`$ assigned labels satisfy

```math
1/(NPH)< |v(\vartheta-r)|\le P/(NH)
```

by disjointness of these error ranges. Remove them. Call a row grouped if assigned and $`|v(\vartheta-r)|\le1/(NPH)`$. All near rows are grouped with $`q_v=1`$ and

```math
vr=D\operatorname{round}(v\theta).
```

In particular neither deletion affects them.

Call the grouped rows with $`q_v=1`$ the core, writing $`U_r`$ for the core on direction $`r`$. The other rows are called far, and their total mass $`\beta`$ at $`2/N`$ per row is at most $`1-2\epsilon`$. Denote the grouped far rows by $`V_r`$. These and the ungrouped rows together satisfy (1) and (2) of [the cyclic lemma](cyclic.md) with $`\vartheta`$ and $`Y=P`$. All deletions cost $`o(1)`$ in covered measure.

## 2. The necessary inequality

Write $`r=r_0/s`$ reduced and $`u_r=st+r_0x`$ for the primitive phase on the two-torus of $`(t,x)`$. The core hits on direction $`r`$ depend on $`u_r`$ alone, with tests $`\|(v/s)u_r\|\le1/N`$. Write $`A_r(u_r)`$ for their joint avoidance indicator.

Retain the least speed at each actual center within the entire far list. Denote the ungrouped retained count's mean by $`\mu_0`$. Let $`C_r`$ be the part of the retained count belonging to $`V_r`$, and put

```math
M_r(u)=\mathbb E_{y\bmod s} C_r((u+y)/s),\qquad
\mu_r=\int M_r.
```

Thus $`\mu_0+\sum_r\mu_r\le\beta`$. The necessary inequality is

```math
\int_{\mathbb T^2}
  \left(\prod_r A_r(u_r)-\mu_0-\sum_r M_r(u_r)\right)_+
  \,dt\,dx=o(1). \tag{4}
```

Indeed use the uniform time $`t+(x+m)\vartheta`$ with independent uniform $`t,x\in[0,1)`$ and independent uniform $`m\in\{0,\dots,H-1\}`$. The core may be replaced by the indicated linear forms at total cost $`O(1/P)`$ by the interval symmetric differences. On their avoidance set the retained far count must be at least one except for a set of probability $`o(1)`$. Average in $`m`$ and use [the cyclic lemma](cyclic.md) in $`L^1`$.

If the core hits alone cover the torus up to $`o(1)`$, the [common-start theorem on a torus](../torus-lines/README.md) gives one direction whose core alone almost covers. Taking $`W`$ equal to its speeds and $`\rho=r/D`$ proves (2).

## 3. Cost at a projected center

Fix $`r`$, and for $`v\in V_r`$ write $`v/s=a_v/q_v`$ reduced. At a real projected center $`z`$ the active rows for phase $`u`$ satisfy

```math
a_v z\in\mathbb Z,\qquad |u-z|\le q_v/(N a_v).
```

Each active row requires $`q_v\mid a_v(y+z)`$ in the cyclic average. Write

```math
b_z(u)=\sum_{v\text{ active at }z}1/q_v.
```

Then $`\int_0^1\sum_z b_z(u)\,du=2|V_r|/N`$ by the interval lengths.

Let $`m_z(u)`$ be the contribution of $`z`$ to $`M_r(u)`$. Since the retained count gives at most one per center,

```math
m_z(u)\le 1-\prod_{v\text{ active at }z}(1-1/q_v)
  \le 1-\exp(-(1+O(1/P))b_z(u)). \tag{5}
```

To see the first inequality, write $`z=c/k`$ reduced. Every required congruence is $`k y+c\equiv0\bmod q_v`$, with $`k`$ a unit modulo $`q_v`$. Thus the events of avoiding each individual congruence are decreasing in the independent prime valuations of $`ky+c`$ truncated at the exponents in $`s`$, using only primes coprime to $`k`$. These events are positively associated by conditioning one ordered coordinate at a time, using nonnegative covariance for functions monotone in the same sense on a single ordered set. The second inequality follows from $`q_v>P`$.

Each profile $`m_z`$ depends on the reduced denominator $`k`$ and the distance from $`z`$, independently of the numerator. For example one can map any numerator to any other by multiplication by a unit modulo a common multiple of $`k,s`$ and all row denominators, chosen to carry the first numerator to the second modulo $`k`$. The induced affine change of $`y`$ is invertible modulo $`s`$, and actual centers $`(z+y)/s`$ are carried to their unit multiples modulo one. All original gcd masks are preserved. The profile is nonincreasing in distance, since each mask is fixed before interval testing. Every radius is at most $`1/(2k)`$ for large $`N`$ since $`q_v\le N^{1/20}`$ and $`k\mid a_v`$.

Consequently for $`0<\lambda\le1`$ the clipped sums

```math
Q_r(u)=\sum_z\min(\lambda,m_z(u))
```

have

```math
\left\|\sum_r\big(Q_r(u_r)-\textstyle\int Q_r\big)\right\|_2^2
  \ll \lambda\beta+\sqrt\lambda\,\beta^{3/2}.
```

Use the [weighted variance bound](../fixed-height/scales.md) separately on each line and pairwise independence of the primitive phases.

## 4. Reducing large groups

Since $`s\le N^{C+1/20}`$ uniformly, take $`Q=N^{o(1)}`$ large enough that

```math
\max_{s\le N^{C+1/20}}\tau(s)=o(Q).
```

Within every $`V_r`$ the part with $`q_v>Q`$ has contribution at each projected center at most $`\tau(s)/Q=o(1)`$, since all active rows with the same denominator require the very same congruence. This remains true with the original winning masks. By the preceding variance estimate, all these parts in (4) may simultaneously be replaced by their means at cost $`o(1)`$.

Fix $`\delta>0`$ small. On each remaining group repeatedly strip off all far rows whose denominators $`q_v`$ are multiples of some common prime $`p`$, whenever they number at least $`\delta N`$. Their aggregate has weight $`\le 1/P`$ at any projected center. Indeed for $`p>P`$ all those tests require a common residue modulo $`p`$, while for $`p\le P`$ they require a common residue modulo the least power exceeding $`P^6`$ by (3). Thus any such group in (4) may be replaced by its mean at cost $`o(1)`$, and there are at most $`1/\delta`$ groups. Write $`V'_r`$ for the remaining rows. After these replacements we may increase any constants to the corresponding raw masses in (4).

Suppose now $`|U_r|+|V'_r|\ge(1/2+2\delta)N`$ on some line. Each prime power $`p^e\Vert s`$ divides all but fewer than $`\delta N`$ speeds there. Thus every such prime power has at most $`(1/2-\delta)N`$ nonmultiples in the original $`V`$. At most that many speeds exceed $`B=\max(U_r\cup V'_r)`$ as well. Take admissible $`L=k!`$ with $`k\to\infty`$ slowly enough that $`L^2\le PH`$. The [simultaneous divisor result with height cutoff](../tight-divisor/strength.md#2-arbitrarily-many-divisors) provides an almost-covering sublist $`W`$ with

```math
v\le LB,\qquad (s/\gcd(s,L))\mid v \quad(v\in W).
```

For near $`v\in W`$,

```math
|vr-D\operatorname{round}(v\theta)|
  \le L/(NPH)+D/(NX)=o(1/L)
```

and $`vr`$ has denominator dividing $`L`$. This proves (2) with $`\rho=r/D`$.

Consequently, along a sequence contradicting (2) with missed measure bounded below uniformly for all candidates, take $`\delta\downarrow0`$ sufficiently slowly by a diagonal choice. In (4) we may assume all nonconstant far groups satisfy

```math
\max_{v\in V'_r}q_v=N^{o(1)},\qquad
|U_r|+|V'_r|\le(1/2+o(1))N
```

uniformly, with the mean replacement cost still $`o(1)`$. The cap concerns the rows retained as nonconstant profiles and the core, and does not automatically permit their deletion in the original list.

## 5. Testing two core directions

Assume all core rows lie on two distinct directions $`r_1,r_2`$. Write $`p_i=\int A_{r_i}`$ and $`u_i=u_{r_i}`$. We record the uniform decorrelation

```math
\int B_1(u_1)B_2(u_2)
\sum_{r\ne r_1,r_2}(M_r(u_r)-\mu_r)=o(1) \tag{6}
```

for any measurable $`|B_i|\le1`$. Here we may use the original or the remaining profiles with their respective means.

Indeed $`\widehat M_r(n)=\widehat C_r(ns)`$ and the proof of [the spectral estimate (2)](spectral.md) applies also to any sublist of globally retained rows, since it uses only the gcd dependence. Thus uniformly at polynomially bounded nonzero frequencies $`|\widehat M_r(n)|\le N^{-1+o(1)}`$. Also the total variation of $`M_r`$ is polynomially bounded, by summing the endpoint contributions and averaging. Therefore each $`M_r`$ may be truncated to frequencies $`\le N^D`$ in absolute value for sufficiently large fixed $`D`$, with total $`o(1)`$ error by Cauchy.

For any such $`r`$, fix a primitive relation

```math
a_r u_1+b_r u_2+c_r u_r=0
```

between the underlying linear forms. The coefficients are nonzero and polynomially bounded, by the two-by-two minors using $`|r-r_i|\le 2/N`$. All integral relations are integer multiples of this one. In particular only polynomially bounded frequencies of the $`B_i`$ are needed, say up to $`R=N^{D'}`$ with $`D'`$ fixed. This Fourier calculation is valid by $`L^2`$ approximation, since $`u_1,u_2`$ are independent. The contribution of this $`r`$ in (6) is bounded by

```math
N^{-1+o(1)}(\alpha_r\beta_r)^{1/2},\quad
\alpha_r=\sum_{0<|n|\le R,\ a_r\mid n}|\widehat B_1(n)|^2,\quad
\beta_r=\sum_{0<|n|\le R,\ b_r\mid n}|\widehat B_2(n)|^2
```

by Cauchy. The ratios $`a_r/b_r`$ are distinct. Hence for each nonzero $`n,m`$ in the ranges there are at most $`4\tau(|n|)\tau(|m|)=N^{o(1)}`$ lines with $`a_r\mid n,b_r\mid m`$. By Parseval $`\sum_r\alpha_r\beta_r\le N^{o(1)}`$. Another Cauchy over at most $`N`$ lines gives (6) with bound $`N^{-1/2+o(1)}`$ besides the negligible tails.

As an immediate consequence, (2) holds if neither core direction has a nonconstant far profile after the replacements. Indeed on a sequence of failures the core sizes on those lines are each at most $`(1/2+o(1))N`$ by §4, so $`p_i`$ are bounded away from zero by the common-start measure bound. Take $`B_i=A_{r_i}`$ in (6). Equation (4) then implies

```math
p_1 p_2\le\beta p_1p_2+o(1),
```

contradicting (1). One missing core direction can be treated by taking its avoidance function identically one and choosing any unused rational direction with bounded denominator within $`O(1)`$ of $`\vartheta`$.

For a precise necessary condition in the remaining cases, pass to weak limits in law of $`M_{r_i}`$ conditional on core miss on each of the two lines. Their means are bounded since $`p_i`$ are bounded below, so such subsequences exist. Let $`d_i`$ be the lower endpoint of the closed support of the respective limits, and let $`b`$ be the subsequential limit of the constant mass plus all off-line means after the replacements. Then

```math
d_1+d_2+b\ge 1. \tag{7}
```

Indeed take $`B_i=A_{r_i}\mathbf1_{M_{r_i}<d_i+\eta}`$. Their integrals are bounded below for each $`\eta>0`$. Use (6) against (4) restricted to their product and let $`\eta\downarrow0`$.

## 6. An unprojected case

Suppose all but $`o(N)`$ of the original rows lie in two grouped directions $`r_i`$, with

```math
\sum_i\sum_{v\in V_{r_i}}\log q_v=o(N\log N).
```

Then (2) follows directly by [the two-line theorem](spectral.md), including when there are nonconstant same-line profiles in (7). Indeed if both lists are nonempty, their maxima $`B_i`$ satisfy $`B_i|\vartheta-r_i|\le1/(NPH)`$. Spacing gives $`\operatorname{lcm}(s_1,s_2)\ge (NPH/2)\min(B_1,B_2)`$. If both sizes are at most $`(1/2+o(1))N`$, the two-line theorem contradicts almost coverage by (1). Otherwise on a subsequence one list exceeds $`(1/2+\eta)N`$ for fixed $`\eta>0`$. The other has mass at most $`1-2\eta`$, so (5) of that paper tested with the larger list's avoidance indicator gives almost coverage by the larger list alone. Its own $`r_i/D`$ proves (2), as also happens trivially when either list is empty. This excludes every sequence of failures of (2).
