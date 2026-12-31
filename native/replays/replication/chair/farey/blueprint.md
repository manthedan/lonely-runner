# How much strict time survives arbitrary changes at the end of a progression?

Research draft, 31 December 2026. Review pending. The [opening audit](../../r1/audit/blueprint.md) found where a previous one-interval formula breaks. Its §§11–15 and the repository's Farey calculations suggested keeping the other intervals. The calculation below permits arbitrary heights and mixes exact multiples of the step with nonmultiples. The companion [optimal allocation](allocation.md) returns to the original family. The arguments here are elementary and independent of the covering bounds or [interval paper](../interval/blueprint.md).

## A. A separate divisibility problem at each missing order

**A1.** Let $`p_N(V)`$ denote the length of the times $`t\bmod1`$ with $`\|vt\|>1/N`$ for every speed in V. Let $`1\le m=o(N)`$, $`Q\ge1`$ integer. Take

```math
V=Q[1,N-1-m]\ \cup\ \{Q a_i/b_i:1\le i\le m\},\qquad
(a_i,b_i)=1,\quad b_i\mid Q.
```

All entries are positive integers and distinct. The case $`b_i=1`$ is explicitly allowed. Set $`R=\log(N/m)`$, $`B_N=m^2R/N^2`$. All little-oh estimates are uniform in Q and the choices of speeds as $`N/m\to\infty`$.

**A2. The formula.** Assign each row i to at most one integer $`s\in[N-m,N-1]`$ dividing $`a_i`$, arbitrarily if several exist, and always to one if possible. At s write $`a_i=t_i s`$. For $`0\le\theta\le1`$, let $`P_s(\theta)`$ be the probability that one uniform integer modulo Q is divisible by none of the $`b_i`$ assigned there with $`t_i/b_i\le e^{R\theta}`$. An active 1 forces zero. An empty family gives one. Then

```math
p_N(V)=\frac{2R}{N^2}\sum_{s=N-m}^{N-1}(N-s)\frac{\varphi(s)}s
\int_0^1P_s(\theta)\,d\theta + o(B_N). \tag{1}
```

One may also use **all** the s dividing each numerator. No height bound, independence of different s, or lower bound for the right side is assumed. The error is additive.

**A3. A converse.** For each fixed $`0<\epsilon<1`$ let $`E_\epsilon`$ consist of those s for which there is no speed $`Qst\in V`$ with $`1\le t\le(N/m)^\epsilon`$ integral. Then

```math
p_N(V)=o(B_N)\quad\Longleftrightarrow\quad
\sum_{s\in E_\epsilon}(N-s)\varphi(s)/s=o(m^2)
  \quad\text{for every such }\epsilon. \tag{2}
```

If $`m\ge N^\delta`$ for any fixed $`\delta>0`$, the right side is equivalent to $`|E_\epsilon|=o(m)`$ for every such $`\epsilon`$. Thus in this range, strict length vanishes compared to the loss from just shortening the progression exactly when almost every missing order has its own integral replacement with multiplier of size $`(N/m)^{o(1)}`$. In particular, a fixed positive fraction of nonmultiples among the m outsiders guarantees $`p_N(V)\gg B_N`$ in this range. Nothing here forces an arbitrary list to have the long prefix. A tiny positive length and only isolated equality points are different outcomes.

## Proof of (1)

**A4. Intervals.** Use $`x=Qt\bmod1`$ and lift uniformly by $`t=(k+x)/Q`$ for $`k\bmod Q`$. Put $`L=N-1-m`$. Adjacent fractions $`a_0/u<c_0/v`$ in the Farey sequence of order L satisfy $`uc_0-va_0=1`$, $`s=u+v>L`$. They correspond once each to coprime ordered pairs $`1\le u,v\le L`$ with $`u+v>L`$. Indeed, after $`a_0/u<1`$ choose $`L-u<v\le L`$ with $`a_0v\equiv-1\bmod u`$. The determinant gives a basis in which any intermediate fraction has two positive integral coefficients, so denominator at least $`u+v`$. The converse follows by choosing $`0\le a_0<u`$ with this congruence for given u,v.

Put $`h=a_0+c_0`$, so $`hu\equiv1\bmod s`$. In this gap the constraints from the first L speeds reduce to $`ux-a_0>1/N,\ c_0-vx>1/N`$. Indeed any numerator and positive denominator at most L give coefficients of opposite signs or a zero in this basis, hence absolute error at least the smaller of the two endpoint errors. The surviving interval exists exactly when $`s<N`$. For $`D=N-s`$ it is

```math
x=(h+z)/s,\qquad -D/(Nu)<z<D/(Nv),\qquad |I_{u,v}|=D/(Nuv).
```

Here $`1\le D\le m`$. Reflection interchanges u and v and preserves the fraction clearing all rows.

**A5. Trimming.** Assume $`N\ge8m`$ and N large. Retain only $`u,v\ge m`$, which automatically meet the upper bound L. The length lost is at most $`6m^2/N^2`$. Indeed on $`u<m`$, $`v\ge N-2m`$ and $`m+1-D\le u`$. Interchange sums using $`\sum_{D=m+1-u}^m D\le um`$, and reflect. When $`u\le v`$, the right side $`z>0`$ also has total length $`O(m^2/N^2)`$ since each such part has length $`D/(Nsv)\ll D/N^3`$. Keep both sides until A9.

**A6. The key counting step.** Fix one extra speed with reduced numerator a and denominator b. A hit on a lift requires an integer j such that

```math
|ax-j|\le b/N,\qquad ak+j=0\bmod b.
```

Let $`f=ah-sj`$. First count nonzero f. Fix s and $`u\le v`$ with $`U\le u<2U`$, a dyadic band starting at $`U\ge m`$. Write $`g=(a,s)`$. Then

```math
0<|f|\le b+aD/(NU),\qquad (f,s)=g,\qquad fu=a\bmod s.
```

There are at most $`2(b+aD/(NU))/g`$ such f, since each is divisible by g. Each allows at most g values of u, by the last congruence and $`0<u<s`$. They determine h and j uniquely. This cancellation does not deteriorate at large gcd. For each pair, intersect its contact interval with the actual gap, and pay the lift probability $`1/b`$. Even if many contacts overlap the sum is at most

```math
2\left(b+\frac{aD}{NU}\right)
\min\!\left\{\frac{3D}{N^2Ub},\,\frac{2}{Na}\right\}
  \le \frac{10D}{N^2U}.
```

Use the first estimate on b and the second on the term with a. Summing dyadically, reflecting and summing D costs at most $`40m/N^2`$ per speed.

**A7. No profitable repetition between orders.** The case $`f=0`$ requires $`s\mid a`$. For one a the distinct integers $`a/s`$ lie in a range of length at most $`am/(N-m)^2`$. After assigning a to one order, there are at most this many additional orders. Each has fewer than N pairs of denominators, each contributing at most $`2/(Na)`$ from the single j. Thus ignoring all the other orders costs at most $`3m/N^2`$ per speed. This works even if a has every integer in the range as a divisor. Across all m speeds A6–7 cost at most $`43m^2/N^2`$. This is the sense in which a single speed cannot be copied effectively across several orders.

**A8. Inside one order.** Now $`a=t_i s,\ j=t_i h`$. On the retained interval the exact test for this particular contact is

```math
b_i\mid sk+h,\qquad t_i |z|\le b_i/N.
```

Both s and $`t_i`$ are coprime to $`b_i`$. The variable $`sk+h`$ is uniform modulo the least common multiple of all b at s. For $`w>0`$ write $`F_s(w)`$ for the avoidance probability using $`t_i/b_i\le w`$, so $`P_s(\theta)=F_s(e^{R\theta})`$. This function is nonincreasing with values in $`[0,1]`$. On $`u\le v`$, integrate on the negative z side and reflect using A5. Up to $`O(m^2/N^2)`$, the answer is

```math
2\sum_s\frac{D}{Ns}\sum_{\substack{m\le u\le s/2\\(u,s)=1}}
  \frac1u\int_0^1 F_s\!\left(\frac{u}{Dy}\right)dy. \tag{3}
```

There is no diagonal with $`u=v`$ since s is large. For the version counting all assignments simply omit A7.

**A9. Passing to a logarithmic integral.** For any nonincreasing $`0\le G\le1`$ one has uniformly for the s in question

```math
\sum_{\substack{m\le u\le s/2\\(u,s)=1}}\frac{G(u)}u
  =\frac{\varphi(s)}s\int_m^N G(u)\frac{du}{u}+o(R).
```

Indeed the interval count has error at most $`2\tau(s)`$ by inclusion-exclusion, where $`\tau`$ counts divisors. On $`[H,s/2]`$ partial summation costs $`O(\tau(s)/H)`$, even for indicators with a jump at an endpoint. Extending the integral from $`s/2`$ to N costs $`O(1)`$. If $`m\ge N^{1/3}`$ take $`H=m`$. Otherwise take $`H=\max(m,\tau(s))`$, losing $`O(1+\log\tau(s))=o(R)`$ below H. Here $`\tau(s)=N^{o(1)}`$ follows by bounding $`e+1\le p^{\eta e}`$ for sufficiently large primes p and absorbing a fixed constant for each smaller prime, for any fixed $`\eta>0`$. In fact in the first regime the error is $`O(1)`$.

**A10.** Apply A9 inside (3). Replacing $`u/(Dy)`$ in the integral by $`u/m`$ costs at most $`\log(m/(Dy))`$ by translation of the integration interval in log u. The y integral of this bound is $`1+\log(m/D)`$, and $`\sum_{D\le m}D(1+\log(m/D))=O(m^2)`$. Replacing s in the prefactor by N costs $`O(B_N m/N)`$. Finally substitute $`u=m e^{R\theta}`$. This proves (1).

## Proof of (2)

**A11.** No row giving a multiplier $`t\le(N/m)^\epsilon`$ with $`b=1`$ can also serve another s. Indeed $`am/(N-m)^2=o(1)`$ in A7 for that row. Outside $`E_\epsilon`$, $`P_s=0`$ on $`[\epsilon,1]`$. This proves sufficiency by letting $`\epsilon\downarrow0`$. Conversely if the exceptional weight is at least $`\eta m^2`$ on a subsequence, discard orders with more than $`4/\eta`$ assigned rows. There are at most $`\eta m/4`$ of those, losing at most $`\eta m^2/4`$ in weight. For every remaining exceptional order and $`0\le\theta\le\epsilon`$ all active denominators exceed one. Choosing a prime from each and avoiding divisibility by all the chosen primes gives $`P_s(\theta)\ge 2^{-\lceil4/\eta\rceil}`$. This contradicts $`p_N=o(B_N)`$.

**A12.** If $`m\ge N^\delta`$, $`\sum_{s=N-m}^{N-1}s/\varphi(s)\ll m`$. Expand $`s/\varphi(s)=\sum_{d\mid s}\mu^2(d)/\varphi(d)`$, where $`\mu`$ is Möbius. The main term is at most $`m\prod_p(1+1/(p(p-1)))`$. Rounding costs $`O(\log N)`$ since $`1/\varphi(d)=d^{-1}\sum_{h\mid d}\mu^2(h)/\varphi(h)`$. Thus any positive proportion of the orders has total $`(N-s)\varphi(s)/s\gg m^2`$ by dropping a small proportion with low D and using Cauchy. This proves the count version, with a uniform positive lower bound on $`p_N/B_N`$ for a fixed positive fraction of nonmultiples by A11. Conversely, the slowly growing multiplier assertion in A3 follows by diagonalizing the count test over $`\epsilon\downarrow0`$.

**A13. Scope.** Already without the m extra speeds the strict length goes to zero. The assertion resolves a finer scale for the prescribed prefix, and has no direct implication for a list with no such prefix. It does not classify isolated safe times. The $`o(B_N)`$ scale allows for example replacing every missing s by $`2s`$. For $`m\ge N^\delta`$, replacing each by $`t_N s`$ with integer $`t_N\asymp(N/m)^\alpha`$, $`0<\alpha<1`$, instead leaves fraction $`\alpha+o(1)`$ of the length before insertion. Indeed no other s is assigned, all the integrals are $`(\log t_N)/R`$, and A12 lower bounds the total weight. The formula before insertion follows with no tests in A8. See the [finite checks](results.txt).
