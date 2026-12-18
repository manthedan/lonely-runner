# One return direction under a divisor condition

[Main results and proof index](README.md)

## 1. Statement

Use

```math
p_N(V)=\Pr_{t\in\mathbb T}\big(\|vt\|>1/N\text{ for all }v\in V\big)
```

with uniform $`t`$. Take $`|V|\le N`$ distinct positive integer speeds and suppose $`p_N(V)\to0`$. Call such lists almost covering. At each rational center of the intervals from $`S\subseteq V`$ keep the interval from the least speed giving that center. Write $`M(S)`$ for the sum of lengths after this retention within $`S`$. It is monotone and $`M(S)\le2|S|/N`$.

Fix $`k`$ and $`\epsilon>0`$. Take any $`X\to\infty`$, a real $`\theta`$ and distinct rationals $`r_1,\ldots,r_k`$. Write

```math
s_i=\operatorname{den}(r_i),\qquad
q_i(v)=\operatorname{den}(v r_i),\qquad
a_i(v)=v/\gcd(v,s_i),
```

so that $`v/s_i=a_i(v)/q_i(v)`$ in lowest terms. All these data may vary with $`N`$. Assume that outside a set $`E`$ with $`M(E)\le1-\epsilon`$ every speed admits an $`i`$ with

```math
|v(\theta-r_i)|\le1/(NX),\qquad q_i(v)\le K \tag{7}
```

for a fixed $`K`$. In particular, one can take $`K=1`$ and at most $`(1/2-\epsilon)N`$ arbitrary exceptions.

Call a speed a candidate at $`i`$ if $`|v(\theta-r_i)|\le1/N`$. For every $`i`$ suppose one of the following holds.

* For some fixed $`C`$, all candidates with $`q_i(v)>1`$ have $`v\le C N s_i`$.
* For uniform $`j`$ modulo $`s_i`$,

```math
\lim_{L\to\infty}\limsup_N
\Pr\big(\exists\text{ candidate }v:\ q_i(v)>L,\ q_i(v)\mid j\big)=0.
\tag{8}
```

* For every $`b>0`$,

```math
\lim_{L\to\infty}\limsup_N
  \frac1N\sum_{\substack{v\text{ candidate}\\q_i(v)>L}}
\Pr_{n\bmod v}\big(\gcd(n,a_i(v))>q_i(v)^b\big)=0. \tag{9}
```

Uniform residues are used throughout. All three tests may be restricted to candidates in $`E`$, since the proof only needs outside contributions.

**Theorem.** There are an almost-covering sublist $`W\subseteq V`$ and an index $`i`$, possibly depending on $`N`$, for which

```math
v r_i=\operatorname{round}(v\theta)
  \quad(v\in W,\ \|v\theta\|\le1/(NX)).
```

There is no other height assumption.

We will also give a necessary condition in terms of the actual projected counts, before using any of the three tests.

## 2. Passing to a fixed finite set of denominators

By [fixed height, Theorem 1](../fixed-height/README.md) we may pass to an almost-covering sublist and divide all surviving speeds by their gcd $`g`$ to have $`v\le N^{C_0}`$ for fixed $`C_0`$. Replace $`\theta,r_i`$ by $`g\theta,g r_i`$. Tested products, membership in the candidate sets and $`q_i(v)`$ are unchanged. The new $`s_i`$ is $`s_i/\gcd(s_i,g)`$, so the ratio $`v/s_i`$ does not increase, and the new $`a_i(v)`$ divides the old one. Thus (8) and (9) persist, using the same random integer in each comparison, uniform modulo the larger modulus. The retained count before division pulls back from that after division by $`t\mapsto gt`$, so the exceptional mass cannot increase. The claimed conclusion for the sublist also pulls back. Subtract a common integer from $`\theta,r_i`$ to arrange $`0\le\theta<1`$, and decrease $`X`$ if necessary to make it $`N^{o(1)}`$.

Work along any subsequence. Extract further so the fractions, normalized by $`N`$, of candidates in $`E`$ with each fixed value of $`q_i(v)`$ converge. Given an arbitrarily small fixed $`\eta>0`$, take $`L\ge K`$ large and then $`T_N\to\infty`$ slowly so that deleting at most $`\eta N`$ speeds removes from $`E`$ every candidate with

```math
L<q_i(v)\le T_N
```

for any $`i`$. Indeed the limiting fractions at fixed values sum to at most one per line, so their tails are small, and a diagonal choice handles the slowly growing cutoff.

Fix $`D=L!`$, $`\vartheta=D\theta`$, $`\rho_i=D r_i`$. Prepare the surviving rows as in [Two directions §1](../period-two/two.md#1-preparation), with $`\vartheta`$ in place of $`\theta`$. Assign a rational $`r`$ when

```math
\operatorname{den}(v r)\le N^{1/20},\qquad
|v(\vartheta-r)|\le N^{-1+1/20}.
```

It is unique by spacing. Choose $`P\to\infty`$ sufficiently slowly and an integer $`X^{1/2}/2\le H\le X^{3/4}`$ so that, after deleting $`o(N)`$ rows, every assigned row has either

```math
|v(\vartheta-r)|\le1/(NPH)
  \quad\text{or}\quad |v(\vartheta-r)|>P/(NH).
```

Use disjoint gaps from $`H=\lfloor X^{1/2}P^{4j}\rfloor`$ with the number of choices tending to infinity. Call the first class grouped. We can impose $`DPH\le X`$ because $`D`$ is fixed.

Take as core $`U_i`$ the grouped rows assigned $`\rho_i`$ with $`q_i(v)\le L`$. They have $`v\rho_i`$ integral. All original rows outside $`E`$ still present belong to the core by (7). Each core row satisfies the desired equality whenever it is near, since

```math
|v\rho_i-D\operatorname{round}(v\theta)|\le1/(NPH)+D/(NX)<1.
```

Work with the nonempty cores only. Their rational directions have polynomially bounded numerator and denominator because $`v\le N^{C_0}`$, $`v\rho_i`$ is integral and $`\vartheta`$ bounded.

## 3. Projected counts on the distinguished lines

Retain within the entire surviving list outside the cores, writing $`Z`$ for its count and keeping its masks on every subcollection. We have $`\int Z\le1-\epsilon`$. For each grouped rational $`r=r_0/s`$ in lowest terms use the primitive phase

```math
u_r(t,x)=s t+r_0 x.
```

Let $`A_i`$ be the indicator of avoiding all $`\|(v/s)u\|\le1/N`$ for $`v\in U_i`$, using here $`r=\rho_i`$. On the two-torus put

```math
B(t,x)=\prod_i A_i(u_{\rho_i}(t,x)).
```

Write $`Z_r`$ for the portion of $`Z`$ grouped at $`r`$, and $`\mu_0`$ for the mean of its ungrouped portion. Set

```math
M_r(u)=\mathbb E_{y\bmod s} Z_r((u+y)/s),
  \qquad \mu_r=\int M_r.
```

Use zero when there are no such rows.

As in [Two directions §7](../period-two/two.md#7-the-two-core-events),

```math
\left\|\mathbb E_{0\le m<H} Z(t+(x+m)\vartheta)
  -\mu_0-\sum_r M_r(u_r(t,x))\right\|_{L^1(t,x)}=o(1). \tag{10}
```

Here $`t,x`$ are uniform in $`[0,1)`$ and $`m`$ ranges over integers. To check the hypotheses, apply [the cyclic lemma](../period-two/cyclic.md) with $`Y=P`$ after splitting off the grouped rows with $`\operatorname{den}(v r)\le P`$. The denominator and gap conditions hold on the remainder since any violating approximant would be assigned and grouped. All masks are those of first winning centers.

On the split part replace the shift by $`(x+m)r`$ on each row at total cost $`O(1/P)`$ by interval symmetric differences. Within one direction use $`t+xr=(u+y)/s`$ modulo one, with $`u`$ uniform on $`[0,1)`$ and $`y`$ independently uniform modulo $`s`$ at each fixed $`x`$. By [the cyclic lemma §1](../period-two/cyclic.md#1-a-projected-center), each projected center contributes a translated gcd mask in $`y`$ bounded by one. Averaging along $`y+m r_0`$ instead of taking the full mean costs squared error at most $`\delta_H`$ times its mean at that center, with $`\delta_H\to0`$ uniformly. The expected total number of active centers is at most $`2P`$ since each speed contributes at most $`2P/N`$. Cauchy therefore bounds the integrated sum of errors by $`O(\sqrt{P\delta_H})`$. Choose $`P`$ slowly enough that this tends to zero over the whole permitted range of $`H`$.

At the same time the shifted core indicators agree with their two-torus versions except on a set of measure $`O(1/P)`$ by the same symmetric differences. On core avoidance the outside count must be at least one except on a set of probability at most $`2\eta+o(1)`$, by the deletions. Averaging in $`m`$ and using (10) gives

```math
\int \big(B-\mu_0-\sum_r M_r(u_r)\big)_+
  \le2\eta+o(1).
```

**Necessary condition.** Let $`\beta=\mu_0+\sum_{r\notin\{\rho_i\}}\mu_r`$ with the distinguished set taken only over nonempty cores. Then

```math
\int\left(B-\beta-\sum_i M_{\rho_i}(u_{\rho_i})\right)_+
  \le2\eta+o(1). \tag{11}
```

This step uses none of the three divisor tests.

Indeed we can replace all off-line profiles by their means against any product of bounded tests of the $`u_{\rho_i}`$ of polynomial total variation. For one row $`v`$ grouped at $`r=r_0/s`$ write $`v/s=a/q`$ reduced. Its term in $`M_r(u)`$ is

```math
\frac1q\sum_{n\in\mathbb Z}
\omega_v(\gcd(a,n))\mathbf1_{\{|a u-n|\le q/N\}},
```

for a function $`0\le\omega_v\le1`$. In the definition of $`M_r`$ the constraint is $`q\mid ay+n`$, of probability $`1/q`$. Given that constraint, the numerator $`(ay+n)/q`$ ranges uniformly over one residue class modulo $`a`$ among residues modulo $`v`$. That class has gcd $`\gcd(a,n)`$ with $`a`$. The conditional mean of the original mask depends only on this gcd, since units modulo $`a`$ lift to units modulo $`v`$ and preserve the mask.

Thus the term at $`u_r`$ is $`2/N`$ times $`Y_v`$ of [the strip estimate (6)](planes.md#1-the-estimate), up to endpoints, with

```math
w_v=a(s,r_0),\qquad \ell_v=2q/N.
```

The heights are polynomial since $`s\mid vq`$, $`q\le N^{1/20}`$ and $`r`$ is bounded. The first coordinate $`as=vq`$ fixes $`v`$ up to $`N^{o(1)}`$ possibilities by the divisor bound. Hence (6) gives the asserted replacement, also when the number of nonempty cores varies within the fixed bound. With no cores just take means.

For the positive part in (11), restrict to $`B=1`$, and partition each distinguished profile at a fixed mesh $`\delta>0`$ up to one, adding a final range $`[1,\infty)`$. On each product of cells where the lower endpoints plus $`\beta`$ sum to less than one, integrate the signed expression using the preceding replacement. These cell indicators times $`B`$ are products of the required tests, since all profiles and core indicators are step functions with polynomially many endpoints. The union of these finitely many cells contains the positive set and has signed loss at most $`k\delta`$. The sum of the corresponding integrated expressions before replacement is at most $`2\eta+o(1)`$ by the previous inequality. Sending $`\delta`$ to zero proves (11).

## 4. The three tests

On a distinguished line $`r=\rho_i`$ each row of $`Z_r`$ belongs to $`E`$ and is a candidate at $`i`$ with $`q_i(v)>T_N`$. With $`s=\operatorname{den}(\rho_i)`$ write

```math
v/s=a/q,\qquad
q=q_i(v)/\gcd(q_i(v),D),\qquad a\le D a_i(v).
```

In particular $`\min q\to\infty`$. We show

```math
\|M_r-\mu_r\|_2=o(1). \tag{12}
```

The projection modulus in [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) is $`s`$. The masks are nonnegative, depend only on the gcd and still obey the total weight bound of one at each actual center.

In the first case $`v\le CDNs`$ for all these rows. Apply [the thin window bound](../projection-cuts/window.md) directly. In case (8) the event that some $`q`$ divides a uniform integer $`j`$ implies that some $`q_i(v)`$ divides $`Dj`$. Its probability is at most $`D`$ times the probability in (8) for cutoff $`T_N`$, since the uniform law multiplied by $`D`$ modulo $`s_i`$ has density at most $`D`$. The projection theorem gives (12).

Finally suppose (9) holds. Fix small $`b>0`$. For a center $`n/v`$ discard it if $`h=\gcd(n,a)>q^b`$. Since $`a/a_i(v)=\gcd(s_i,D)/\gcd(q_i(v),D)`$ is an integer at most $`D`$, discarded mass is $`o(1)`$ by (9) with exponent $`b/2`$. The discarded count has $`L^2`$ norm $`o(1)`$ also before projection by [the weighted second moment](../fixed-height/scales.md), since the extra condition is a gcd test.

At any projected center of reduced denominator $`d`$ and within one speed range $`J<v/s\le2J`$, the remaining rows have $`a=d h`$ and $`h\le q^b`$. Put $`Y=d/(2J)`$. Then

```math
Y\le q\le(2Y)^{1/(1-b)}\le Y^{1+4b},
```

for large $`N`$ since $`Y\ge q^{1-b}/2\to\infty`$. As in [the final thin window step](../projection-cuts/window.md), the total projected weight in this range is at most the probability that a uniform integer has some divisor in this window. That probability has limsup tending to zero as $`b\downarrow0`$, uniformly in the range and center. Apply the projection theorem and take $`b`$ arbitrarily small, obtaining (12).

## 5. Conclusion

By (11) and (12) all profiles may now be replaced by their means. Their total with the ungrouped mean is at most $`1-\epsilon`$. Hence

```math
\epsilon\int B\le2\eta+o(1).
```

If the theorem failed, along some subsequence every admissible sublist and choice of index would have missed probability bounded below by a common positive constant. Apply the preceding argument and take $`\eta\downarrow0`$ along a diagonal to obtain a sequence of two-torus almost covers by the core forms. These are integral with common start, and their lines are exactly the distinct core directions. By [the torus direction theorem](../torus-lines/README.md#the-direction-that-almost-covers), one such line alone almost covers. Its missed probability is the ordinary $`p_N(U_i)`$ by the uniformity of the primitive phase. This contradicts the lower bound since all near rows there satisfy the required equality. The theorem follows.
