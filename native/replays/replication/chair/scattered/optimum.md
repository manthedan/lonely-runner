# A finite prime set determines the optimum over scattered deletions

Research draft. See the [review map](../../blueprint.md) for the scope of subsequent checks. Notation and estimates U are in [the simultaneous formula](blueprint.md). We minimize over the missing positions themselves as well as the replacement speeds. Fixing all positions first is a different optimization.

## J1. Statement

Let $`N\to\infty`$, $`1\le k\le m=o(N)`$, $`H_*=\log\log\log N=o(k)`$, and $`m=o(k\sqrt{\log(N/k)})`$. Of the m added speeds exactly k are outside $`Q\mathbb Z`$. Write

```math
B=k^2\log(N/k)/N^2,\qquad C=\prod_{p\ {\mathrm{prime}}}(1+1/(p(p-1))).
```

Allow either any positive integer Q or only odd Q. All speeds are positive integers, distinct and of arbitrary height. For the infimum over every such race with $`N-1`$ speeds as in U1,

```math
\inf p_N(V)=(K+o(1)) B.
```

The following are the proposed exact values. In the last column an entry M means that along any sequence of prescribed steps in that class, the same asymptotic optimum is achievable **if and only if** $`M\mid Q`$ eventually.

| steps | $`CK`$ | $`M`$ |
|---|---:|---:|
| all | $`3024966/5245085`$ | $`210=2\cdot3\cdot5\cdot7`$ |
| odd | $`41127/60500`$ | $`105=3\cdot5\cdot7`$ |

The upper constructions may be required to have gcd one. A fixed $`Q=1`$ permits no such races with $`k>0`$, and the necessity statement includes that trivial obstruction. These are strict lengths. The scale in J1 tends to zero.

## J2. From a candidate minimizer to a short list of missing positions

Consider any sequence with $`p_N/B`$ bounded. Choose k unpaired holes by U1. By (L), $`\sum\log_+(d/k)=O(k)`$ since $`H_*/k=o(1)`$ and $`mk/N^2=o(B)`$. Keep those with $`d\le Tk`$ for fixed $`T>1`$, losing at most $`O(k/\log T)`$ positions. Denote the retained set by S.

On S the central contacts from integral insertions at q are inside $`0<y\le2d/N`$ since q is unpaired. Discarding them costs $`O_T(k^2/N^2)`$ in length. No retained multiple is present. Apply U5 with $`L=\lfloor Tk\rfloor`$ to the k nonintegral rows, assigning each to at most one q in S. This costs $`O_T(k^2/N^2)`$. Write $`n_q`$ for the number of assignments at q. Thus $`\sum_S n_q\le k`$, even for insertions of unbounded height.

## J3. Make all divisibility tests as strong as possible

At q enumerate the eligible primes $`p_1<p_2<\cdots`$ in the allowed class (all primes, or odd primes), excluding those dividing q. Write $`A_0=1,\ A_j=\prod_{i=1}^j(1-1/p_i)`$. These depend on q. To model an omitted prime in the last column of J1 simply delete it from the class. Choosing one prime factor from each assigned denominator and requiring it not to divide Z only reduces avoidance. These prime tests are independent for distinct primes. Thus the surviving fraction on each interval is at least $`A_{n_q}`$. Equality for the central model can be achieved, when the primes divide Q, by distinct ratios $`q/p_i`$ blocking the entire interval on the corresponding lifts. Repeated prime powers cannot improve the lower bound.

## J4. Uniform harmonic approximation

Put $`x=d/k,\ Y_q=\beta(q)`$ and $`R=\log(N/k)`$. For $`1\le d\le Tk`$,

```math
\sum_{d\le F<N,\ (F,q)=1}\frac1F
  =Y_q R+o(R)+O_T(1+\log_+(k/d)).
```

Replace d by k at the cost of the last term. If $`k\ge N^{1/3}`$ use inclusion-exclusion and partial summation with error $`O(\tau(q)/k)`$. Otherwise start at $`\max(k,\tau(q))`$, with error $`O(1+\log\tau(q))=o(R)`$. Since $`\sum_{d\le k}d\log(k/d)=O(k^2)`$ and $`q/N\to1`$ uniformly, U2–5 and J2–3 imply

```math
p_N/B\ \ge\ \frac{2}{k}\sum_{q\in S}xY_q A_{n_q}-o_T(1). \tag{1}
```

Here errors marked $`o_T(1)`$ vanish at fixed T as N grows. For prescribed attainable prime assignments the same expression bounds the cost of those sites from above with this error. Other contacts only reduce their central lengths.

## J5. Limit of the sites

On $`0<d\le Tk`$ with measure $`1/k`$ per d, the pair consisting of x and prime divisibilities of $`N-d`$ converges on finite prime sets to Lebesgue measure on $`(0,T]`$ times independent indicators of probabilities $`1/p`$. This follows by counting residue classes. The factor $`Y_q`$ converges jointly to
$`Y=\prod_{p\text{ indicated}}(1-1/p)>0`$ almost surely in the limit law.
Indeed primes $`D<p\le\log N`$ contribute at most $`O(T/D)+(H_*+O(1))/k`$ to the integral of $`-\log Y_q`$ by counting $`\le Tk/p+1`$ occurrences. Larger primes contribute $`o_T(1)`$ as in U8. The infinite product in the limit has finite expected logarithmic loss. This proves weak convergence by truncation. Any boundary defined by one positive threshold for x at given prime data has zero limiting mass.

## J6. Two prices for positions and rows

For numbers $`a,\nu>0`$, set $`w=xY/a`$. At fixed prime data one may ignore a position or pay $`wA_n+\nu n`$ to select it, receiving unit credit for selection. Define

```math
D(w)=\left(1-\min_{n\ge0}(wA_n+\nu n)\right)_+.
```

For any selected n one has $`wA_n\ge1-\nu n-D(w)`$, including when $`D=0`$. Summing this over S in (1), extending the nonnegative D sum to all $`d\le Tk`$, and using J5 gives

```math
\liminf p_N/B\ \ge\
2a\left(1-O(1/\log T)-\nu-\int_0^\infty\mathbb E D(xY/a)\,dx\right).
\tag{2}
```

Only finitely many primes are needed to evaluate D at the prices below. The choice $`Y_q`$ is used in the finite sum and Y in the limit.

## J7. Exact solution at one position

Enumerate the eligible primes for the limiting indicator data in increasing order. Set

```math
j=\#\{i:\nu(p_i+i-1)<1\},\quad r=\frac{1-j\nu}{A_j},
  \quad w_i=\nu p_i/A_{i-1}\quad(1\le i\le j).
```

The positive-credit region is $`0\le w<r`$. Its minimizing row count $`n(w)`$ starts at zero and increases by one at successive $`w_i`$, with ties immaterial. Indeed the next saving in the first term is $`w A_{i-1}/p_i`$, decreasing with i. The ratio $`(1-i\nu)/A_i`$ exceeds its predecessor exactly under the displayed strict inequality, so r is its maximum. Prices below have no threshold ties involving an integer $`p_i+i-1`$.

Let $`b=\int_0^r n(w)\,dw,\ z=2\int_0^r w A_{n(w)}\,dw`$. Then $`z=r-\nu b`$, and $`\int_0^\infty D(w)\,dw=z/2`$. Indeed the minimum of the affine functions is continuous, is 1 at r and has derivative $`A_{n(w)}`$ off the breakpoints. Integrate by parts.

## J8. Average the exact piecewise-linear calculation

The change of variables $`dx=a\,dw/Y`$ weights the prime law by $`1/Y`$. Its mean is C by monotone convergence and the Euler product. Under the resulting probability measure, divisibilities are still independent and a prime p is eligible, if allowed, with probability $`(p-1)^2/(p^2-p+1)`$. Write bars for these expectations. The following rational computations use J7. The [exact verifier](verify.py) enumerates every eligibility pattern, checks the lower envelope at the endpoints, the integrals, the reached primes and the losses when individual primes are omitted.

| class | $`\nu`$ | $`\bar r=\bar b`$ | eligible primes that get used in at least one state |
|---|---:|---:|---|
| all | $`6415/47571`$ | $`10490170/6992937`$ | $`2,3,5,7`$ |
| odd | $`4865/45992`$ | $`15125/11498`$ | $`3,5,7`$ |

In each case $`11\nu>1`$, so even if earlier primes are absent no larger prime can be used. These prices can be found by equating $`\bar r`$ and $`\bar b`$, both affine between changes of j. Only the verified values are needed.

## J9. Lower bound and strict support test

Set $`a=1/(C\bar r)`$. Let $`T\to\infty`$ in (2). The integral equals $`aC\bar z/2`$, giving

```math
2a(1-\nu)-a^2 C\bar z=(1-\nu)/(C\bar r)=K.
```

Forbidding any one prime listed in J8, keeping these same prices and the law of Y, strictly decreases $`\bar z`$. The verifier checks the rational gaps in $`C`$ times the lower bound. Equivalently on a positive-probability state the omitted prime is the first eligible prime and is used strictly on an interval of positive length. This proves necessity, taking a subsequence with a fixed omitted prime if required.

## J10. Realize both budgets in a race

On the full limiting space select $`w<r`$ with $`n(w)`$ rows at the J8 prices. Its total measure and its integral of n are respectively $`aC\bar r=aC\bar b=1`$, and its objective $`\int 2xY A_{n(w)}\,dx`$ averaged over prime data is $`a^2 C\bar z=K`$. Restrict to $`d\le Tk`$ and use this prescription with actual divisibilities and $`Y_q`$. By J5 and the zero-measure boundaries, normalized counts and objectives tend to the truncated integrals. The omitted tails vanish as T increases by the finite full integrals. All assertions about adjusting counts below refer to this iterated limit, equivalently to a sufficiently slow diagonal T.

Keep exactly k sites by dropping excess or adding missing sites at free $`d\le3k`$. If necessary drop excess rows, reserving one free nonintegral row. These changes affect $`o(k)`$ positions and cost $`o(1)`$ in the normalized objective since the selected $`xY_q`$ are bounded by $`a\max r`$ and newly selected positions by 3. Use the chosen $`Qq/p_i`$ as insertions, possible whenever $`M\mid Q`$. Complete to k nonintegral insertions with distinct positive integers outside $`Q\mathbb Z`$, including 1. The assigned ones all exceed 1 for sufficiently large N, and are distinct by reduction. Extra tests can only decrease the upper bound in U2.

Select $`m-k`$ further free positions at $`d\le2m`$ and pair them by $`2Qq`$. Their central length is $`O(m^2/N^2)`$ since only $`F<2d`$ can contribute. U2 and the upper version of J4 give the desired result since $`m^2/N^2=o(B)`$. All height restrictions here apply only to particular constructions. No compactness assumption on insertion heights enters the lower bound.

## J11. What remains

The equation of the two prices answers the optimization when the $`k`$ unpaired positions can themselves be chosen, and $`H_*/k\to0`$. The terminal prescription in [B](../farey/allocation.md) fixes the positions and also charges a separate interval near zero. Its optimizer need not use the same primes. A quantitative law at the transition $`m\asymp k\sqrt{\log(N/k)}`$ would have to control the $`O(m^2/N^2)`$ terms in (U) at leading order. Nothing here forces a progression in a race without that initial structure.
