<!-- Sprint 10 (29 December 2026) source file, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# How the quarter-radius test gives an ordinary lonely time

29 December 2026 · Chair's reconstruction after independent review. Read [Recovery](recovery.md) for the detailed estimates and Review (sprint file `round4/recover/REPORT.md`, not shipped) for attempts to break the argument. This is a mathematical draft using the project inputs (sprint file `DEPENDENCIES.md`, not shipped). Its ordinary conclusion is a sufficient condition. There is no proof that every list meets the condition.

## 1. The statement and the distinction at equality

Let $`V`$ consist of $`N-1`$ distinct positive integers of any size. Normalize length on $`\mathbb R/\mathbb Z`$ to one. Put

```math
L=\max_t\min_{v\in V}\|vt\|,\quad
p_N=\Pr_t(\min_{v\in V}\|vt\|>1/N).
```

For each $`v`$, draw open arcs about all $`a/v`$ of radius $`c/(Nv)`$. At repeated rational centers keep the widest arc. Write $`X_c`$ for the number of these centers active at time $`t`$, $`D_c=\Pr(X_c\ge2)`$, and $`P_g=g\{1,\dots,N-1\}`$.

**Result on the cited inputs.** There is an absolute $`\epsilon>0`$ such that for all sufficiently large $`N`$, $`D_{1/4-\epsilon}\le\epsilon`$ implies either $`L>1/N`$ or $`L=1/N`$ with the entire closed safe set given by

```math
\{t:\ gt=a/N\bmod 1,\ (a,N)=1\},\qquad g=\gcd V.
```

In the latter case there are exactly $`g\varphi(N)`$ isolated safe points. There is no effective value of $`\epsilon`$ here. Ordinary failure means $`L<1/N`$. The equality case has $`p_N=0`$ too.

The input to this conclusion is the following recovery statement for $`|V|\le N`$, with the scale $`N`$ still fixed by the test. As $`N\to\infty`$,

```math
p_N+D_{1/4}\to0
  \quad\Longleftrightarrow\quad
\min_{g\in\mathbb N_{>0}} |V\triangle P_g|=o(N).
\tag{A}
```

It is the only place in this proof where the two radii are used together. The right-to-left direction even works at $`c=1/2`$. Multiplication of time by $`g`$ preserves uniform length and active-center counts under common dilation. The lift of a single center has spacing $`1/g`$, so these lifts cannot be active together. In the undilated list the $`N`$ consecutive multiples of time force a gap at most $`1/N`$. Two different fractions with denominators $`i,j<N`$ are separated by at least $`1/(ij)`$, larger than their summed half-radius widths. One edit changes either probability by $`O(1/N)`$.

## 2. Extract one rational family

Suppose $`p_N+D_c\to0`$ with fixed $`0<c\le1/2`$. Uniform integrability of $`X_c^2`$ gives $`\mathbb E X_c(X_c-1)\to0`$ by truncation. Meanwhile $`\mathbb E X_c=c\mathbb E X_1\ge c(1-p_N)`$, since the ordering of interval widths is independent of $`c`$. The project theorem on products of distinct-center counts now has two uses.

1. If every grid $`d[1,CN]`$ has $`o(N)`$ labels uniformly in $`d`$ for each fixed $`C`$, the product estimate on the list against itself contradicts these two limits. Pass to a subsequence with $`\gg N`$ labels in one such grid, and call them $`A`$. Counting primitive fractions at indices $`i`$ gives $`\mathbb E X_c(A)\gg1`$ by Cauchy–Schwarz and $`\sum_{i\le CN}i/\varphi(i)=O_C(N)`$.
2. Take nested boxes $`V_j=\{v\in V:j!v/d\in\mathbb Z,\ v/d\le jN\}`$. Pass to fixed-$`j`$ count limits divided by $`N`$, then take $`j_N\to\infty`$ slowly enough that $`S=V_{j_N}`$ attains their supremum in the limit. The complement $`W`$ escapes every fixed rational enlargement of the grid. The product estimate between $`W`$ and $`A`$ gives $`\mathbb E X_c(W)=o(1)`$. Indeed two different centers elected internally still count as two for the full list, regardless of which speed now wins. Their summed overlap is bounded by the full factorial moment.

Hence $`p_N(S)\to0`$ and $`S`$ lies up to arbitrarily small count error in a fixed box chosen for that error. The discarded complement has negligible **mean**. Its cardinality could still be large.

## 3. Make the height cap independent of the error

Choose $`0<\tau<1/100`$, then $`j`$ leaving at most $`\tau N`$ exceptions in $`S`$. Put $`G=d/\gcd(d,j!)`$, $`C=j!j`$. Inside that box all speeds belong to $`G[1,CN]`$. On the whole of $`S`$, write $`v/G=u/b`$ in lowest terms. The fraction with $`\max(b,u/N)>H`$ tends uniformly to zero as $`H\to\infty`$ after the upper limit in $`N`$, by the larger fixed boxes.

**Find an order.** Fix small $`\delta,\xi>0`$ and $`\eta>0`$ with $`2C\eta<\delta/2`$. Choose $`q`$ uniformly in $`((1-\delta)N,(1-\delta/2)N)`$ with $`\varphi(q)/q>1-\xi`$ and no prime factor through a large fixed $`P`$. Choose $`A\bmod Gq`$ uniformly subject to being prime to $`q`$ and avoiding primes through $`P`$ dividing $`G`$. With $`z`$ uniform on $`[\eta,2\eta]`$, test

```math
t=(A+z/N)/(Gq).
```

For fixed parameters the sample has bounded density by reduced-fraction spacing. Thus a hit by $`S`$ occurs with probability $`1-o_N(1)`$.

A hit gives an integer $`r=bq\ell-uA`$ with $`|r-zu/N|<bq/N`$. In the chosen integral box this forces $`r=0`$. At $`r=0`$ one has $`u=kq,\ b\mid A,\ k<b/\eta`$. The intended outcome is $`b=1`$, an actual label $`Gkq`$. Here is why the exceptional labels cannot account for almost every sample, even if $`G`$ and the speeds grow arbitrarily fast.

* For a nonzero $`r`$ with $`(u,q)=1`$, summing over a window of fewer than $`2b`$ in length cancels the bias from sieving $`A`$ at primes of $`b`$. This costs at most $`2/\varphi(q)\le4/N`$ per exception.
* For $`r=0,b>1`$, $`b`$ has no prime factor through $`P`$. In a band $`b\asymp T`$ the cost per label is $`O(P^{1/32}D_T(u)/(NT))`$, where $`D_T`$ counts divisors up to a fixed multiple of $`T`$. Expanding a sufficiently high fixed moment by least common multiples leaves $`O_B(NT^{-B})`$ labels above $`D_T>T^{1/4}`$ for any prescribed fixed $`B`$.
* For $`r\ne0,\ e=(u,q)>1`$, put $`T\asymp\max(2,b,u/N)`$. Then $`P<e\le|r|\ll T`$. For $`e\le\sqrt T`$, summing over the allowed multiples of $`e`$ and averaging displacement costs $`O(1/N)`$ per label. The total vanishes by the box-tail condition. For $`e>\sqrt T`$, the extra probability of having such a divisor of $`q`$ is $`O(P^{1/32}T^{-1/4})`$ off the same moment exceptions. Multiplying by the weaker $`O(P^{1/32}/N)`$ estimate and summing over at most $`N`$ labels gives $`O(P^{1/16}T^{-1/4})`$ per band. The dyadic sum over $`T>P/3`$ is $`O(P^{-3/16})`$.

These are [Recovery §§5–8](recovery.md) and Review §§7–10 (sprint file `round4/recover/REPORT.md`, not shipped). All unwanted hits together cost at most $`4\tau+o_P(1)`$ after taking the upper limit in $`N`$. Fix $`P`$ large. We get linearly many distinct orders $`q`$ supplied by a single $`k\le\lceil1/\eta\rceil`$.

**Use the order.** On any fixed integral box, all but $`o(N^2)`$ label pairs satisfy

```math
c(v+w)\le(1+\alpha)N\gcd(v,w)
\tag{B}
```

for every fixed $`\alpha>0`$. Indeed discard indices below $`\rho N`$, then each robust violation supplies a distinct-center overlap of length $`\gg N^{-2}`$ via the smallest nonzero determinant. At such a time each reduced denominator is $`\gg N`$ by spacing against the other center. Both the number of centers and the number of their representing indices are bounded in that box. A positive proportion of violations would give positive $`D_c`$. Send $`\rho`$ down to zero.

Choose one supplied $`q`$ losing only $`o(N)`$ pairs in (B). Also discard indices $`i\le CN`$ sharing a prime with $`q`$, losing at most $`(C+1)\xi N`$. For $`v=Gkq,w=Gi`$, now $`\gcd(kq,i)=\gcd(k,i)=l`$. For $`0<\delta,\alpha<1/4`$,

```math
\frac{k}l\le\frac{1+\alpha}{c(1-\delta)}<\frac2c,
  \qquad \frac ik\le\frac{(1+\alpha)N}c.
```

The reduced denominator of $`i/k`$ divides $`L_0=\operatorname{lcm}(1,\ldots,\lceil2/c\rceil)`$ and also divides $`Gk`$. Thus these speeds belong to

```math
\frac{Gk}{\gcd(Gk,L_0)}[1,2L_0N/c].
```

The multiplier $`2L_0/c`$ contains **no error parameter**. Choose $`\xi\ll\tau/(1+C)`$ after $`C`$. First minimize the miss over steps at this cap, then let $`\tau\to0`$. This produces a grid sublist whose own miss tends to zero. At $`c=1/4`$ the cap is $`6720N`$.

## 4. Why the quarter radius suffices

Divide out the grid step. The resulting sublist still has vanishing miss and doubles. The fixed-height alternative in the project proofs (sprint file `DEPENDENCIES.md`, not shipped) either gives $`o(N)`$ edits from $`M[1,N]`$ or supplies multiples of almost every order $`Q`$ close to $`2N`$ with sufficiently small totient deficit. Use the corrected multiplicity estimate in the latter branch.

Choose a small fixed $`\lambda>0`$ and orders in $`(2+\lambda,2+2\lambda)N`$ avoiding primes through a large fixed cutoff $`P>6720`$. The sieve in §3 gives $`\gg_\lambda NP^{-1/32}`$ admissible orders. The number of pairs sharing any prime above $`P`$ is $`O_\lambda(N^2/P)`$, so a positive proportion of all pairs remain coprime for fixed large $`P`$. For their supplying labels $`aQ,bQ'`$ one has $`(aQ,bQ')=(a,b)`$ and

```math
(aQ+bQ')/(N(a,b))>4+2\lambda.
```

The assignment has bounded multiplicity. This contradicts (B) for $`\alpha<\lambda/2`$. The first branch thus fills $`N-o(N)`$ places and the original budget leaves only $`o(N)`$ other labels. This proves (A). At half radius one can finish without this alternative by [Recovery §14](recovery.md).

## 5. Pass from length to the full closed set

Suppose the assertion of §1 fails along a sequence with $`\epsilon\downarrow0,\ N\to\infty`$. Then $`p_N=0`$ and $`D_{1/4}\le3\epsilon`$ since changing $`c`$ by $`s`$ alters the union of possible changes by at most $`2|s|`$. Apply (A) and then the near-progression theorem §§1–7 (`archive/legacy/bounded-height/replacement.md` at c87e930c). It gives $`V=gW`$ where $`W`$ is obtained from $`[1,N-1]`$ by matching each missing $`N-d`$ to an insertion $`k(N-d)`$, $`k\ge2,\ kd<N/2`$. It retains 1, so $`g=\gcd V`$.

Here is the finite endpoint argument from [December 27](equality.md). All unit times $`a/N`$ clear $`W`$. At every closed point both signs of contact must occur or a small translation improves every contact and gives a strict interval. No hole is a unit modulo $`N`$. Otherwise take the least such $`d`$. At a unit time where the missing residue would give a positive contact, some insertion must supply the same residue. Thus $`k'd'=d`$ exactly by the size bounds, contradicting minimality.

For any closed point $`x=gt`$ choose opposite contacts at $`v,w\in W`$. Its reduced denominator is divisible by $`N`$ and divides $`v+w`$. Two original labels force denominator $`N`$. Two inserted residues both lie strictly between $`N/2`$ and $`N`$, so cannot sum to zero modulo $`N`$. For one insertion $`k(N-d)`$, the other label must be $`kd`$. Their sum is $`kN`$, so $`x=a/(kN)`$ and $`ad\equiv\pm1\bmod N`$, impossible. This proves the exact set in §1 and contradicts failure. See the exact endpoint sweeps (sprint file `round4/closed/REPORT.md`, not shipped).

The count restriction matters. With $`N`$ moving speeds $`[1,N]`$ both terms in (A) vanish, yet $`N+1`$ points cannot all be $`1/N`$ apart. With fewer than $`N-1`$ speeds, a zero-length sequence satisfying the same small-double condition is impossible. Indeed (A) gives $`o(N)`$ holes along a would-be countersequence. Add $`gN`$ if absent, then pad to $`N-1`$ speeds. The enlarged list still has zero length and $`o(N)`$ edits, so the same matching would forbid $`gN`$.

## 6. A version testable with integers alone

For each fixed $`\delta>0`$ suppose only $`o(N^2)`$ unordered pairs satisfy $`v+w>(4+\delta)N(v,w)`$, where $`(v,w)`$ denotes gcd. Then $`D_{1/4}=o(1)`$ by the arithmetic proof (sprint file `round4/recover/REPORT.md`, not shipped) §17, giving the ordinary conclusion without any premise on $`p_N`$. With threshold exactly $`4N(v,w)`$ the implication is immediate. A nonzero determinant is impossible below or at it, while every pair costs at most $`1/(4N^2)`$ in distinct-center overlap by summing the decreasing overlap lengths against their integral. The small relaxation above 4 requires an additional bound for unequal speed ratios.

In particular some absolute $`\delta>0`$ suffices with at most $`\delta N^2`$ unordered pairs violating $`v+w\le(4+\delta)N(v,w)`$ for large $`N`$. If no such $`\delta`$ existed, take counterexamples with $`\delta\downarrow0`$ and $`N\to\infty`$ to obtain the preceding hypothesis. None of these criteria excludes a failure with positive collision probability at every fixed smaller radius.
