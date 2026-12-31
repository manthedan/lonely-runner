# First modulus at which all orbits can fall below half

Independent draft, 27 December 2026. This solves the smallest-modulus problem in [Orders §11](orders.md) in its fixed-order sparse regime, using the finite-pattern equivalence there and a finite exhaustion with no bound on the number of rows. The earlier example [Below](below.md) at 12765 is correct.

## Claim

1. For the minimax value $`B_D`$ of [Orders §1](orders.md),

```math
2B_D\ge D\quad(1\le D<10005),\qquad B_{10005}=4928.
```

   Thus 10005 is the smallest order admitting **strictly less** than half at every base of a genuine race, for arbitrarily large counts and boundedly many edits. There is no claim here about larger edit regimes or about the smallest order preventing a strict majority. The lower bounds are uniform over arbitrary finite patterns, even if numerator heights and the number of rows are unlimited. The upper examples are primitive, with explicit safe lifts.

## Necessary conditions on unbounded patterns

2. Write a pair as $`(p,h)`$, $`1<h\mid D`$, $`(p,h)=1`$. It supplies $`h`$ at row $`d`$ precisely for $`p=dm`$ with $`1\le m<h`$. A bad row has

```math
2\#\{0\le u<D:h\nmid u\text{ for all supplied }h\}< D.
```

   Suppose a finite nonempty family of bad rows requires fewer pairs than rows. If all rows are prime to $`Q`$, any one pair supplies at most

```math
c_Q(h)=\#\{1\le m<h:(m,hQ)=1\}
```

   rows. In fact each multiplier must include the full part of $`p`$ supported on primes of $`Q`$. Divide by this same part and count the remaining distinct multipliers. This works also for any subset of the rows with the coprimality property.

3. Start with $`Q=1`$ and all orders $`h>1`$ dividing $`D`$ available. Apply the following two rules until stable.

   * If $`c_Q(h)=1`$, delete every row that gets $`h`$, and all pairs supplying that order. Simultaneous deletion for several such orders is legal. At least one distinct pair per deleted row is removed, so the strict deficit persists, survivors are still bad, and the last row cannot disappear. Remove these orders from availability. This eliminates 2 immediately.
   * If taking **all** remaining orders does not give a bad row, a deficit is impossible. If all remaining orders prime to some prime $`q\mid D`$ together do not give a bad row, then every bad row needs an order divisible by $`q`$. Thus every row is prime to $`q`$ and we adjoin $`q`$ to the squarefree $`Q`$.

   On stabilization, charge every distinct order on a row $`1/c_Q(h)`$. By §2 the total charge is no larger than the number of pairs. Some bad row must therefore have cost strictly below 1. This extends the relaxed cost in Orders §7, retaining constraints forced on **all** surviving rows.

4. The exact test in verify.py (sprint file not copied here), functions `force` and `cheap_bad_row`, resolves 9778 of the 10004 orders by deleting or forcing, and 220 more by the last cost check. For clarity, at order $`h`$ it uses the exact bit mask

```math
(2^D-1)/(2^h-1)=\sum_{j=0}^{D/h-1}2^{jh}
```

   for the blocked residues. The subset enumeration includes all cost-zero orders, drops costs at least the remaining budget, branches in increasing order and ignores multiples of an order already taken. None can improve the surviving count. A subtree is dropped when even all individually affordable remaining orders together leave at least half. The remaining moduli are

```math
4620,\quad 5460,\quad 7140,\quad 7980,\quad 9240,\quad 9660.
```

5. **Row-dependent accounting.** For each of these six moduli start again after removing order 2. Give a row $`d`$ the following charge per distinct order, with zero for any unspecified case.

   | Order | Condition | Charge |
   |---|---|---:|
   |3, 4, 6|always|1/2|
   |8|always|1/4|
   |5|$`3\nmid d`$|1/3|
   |5|$`3\mid d`$, $`2\nmid d`$|1/2|
   |7, 10, 14|$`3\nmid d`$|1/4|
   |11, 13, 20, 22, 28|$`(d,15)=1`$|1/6|

   Each pair costs at most one across the pattern. For the first two lines use $`\varphi(h)`$. For the last two use §2 on the specified row subsets with $`Q=3,15`$ respectively (capacities at most 4 and 6). At order 5 only $`m=1,2,3,4`$ are possible. If $`3\nmid p`$, at most three supply a row. If $`3\parallel p`$, only $`m=3`$ can supply the first kind, and at most one of $`1,2,4`$ can leave an odd quotient for the second kind. If $`9\mid p`$, only odd quotients cost anything and there are at most two. This last compatibility is lost by charging the two kinds separately at their individual worst costs.

6. Conversely, each bad row costs at least one. Function `dual` checks this over the six moduli and the eight possible $`(d,30)`$. It allows every divisor of $`D`$ greater than 2 and prime to $`(d,30)`$, including some that might be impossible because of other factors of $`d`$. The same exhaustive subset test of §4 never finds a bad set at cost below one. This contradicts the deficit. The arithmetic replay is results.txt (sprint file not copied here). This finite step exhausts all possibilities in the specified relaxation.

## Attaining the first loss

7. Take $`D=3\cdot5\cdot23\cdot29=10005`$. Units always survive, giving $`B_D\ge 2\cdot4\cdot22\cdot28=4928`$. Adapt the exponent box of [Below §§2–5](below.md) with row primes $`2,7,11,13,17,19`$, in that order. Use every exponent vector in $`[0,T-1]^6`$, $`T=10000`$, as one row. Give each prime order $`h`$ an additive map on these vectors by dot product with the listed coefficients modulo $`b`$.
   
   | $`h`$ | $`b`$ | coefficients | multiplier set |
   |---:|---:|---|---|
   |3|2|(1,0,0,0,0,0)|1,2|
   |5|3|(1,0,0,0,0,0)|1,2,4|
   |23|12|(1,5,7,9,10,11)|1,2,4,8,16,7,14,11,22,13,17,19|
   |29|13|(1,5,8,10,11,12)|1,2,4,8,16,7,14,28,11,22,13,17,19|

   The extra residue at 29 comes from **28**, allowing removal of the seventh coordinate of Below. The images in each line run once through all residues. Take pairs $`(p,h)`$ with vector in $`[0,T+3]^6`$ and image zero. For every row $`d`$ there is an allowed $`m<h`$ with opposite image, giving $`p=dm`$. Each exponent increases by at most four. The pairs are legal since the row primes are disjoint from the factors of $`D`$. By varying the exponent of 2 last their total number is at most

```math
(T+4)^5\sum_{b=2,3,12,13}\left\lceil(T+4)/b\right\rceil
  =996089791196351254979584 < T^6.
```

   Every row now leaves exactly the units and hence 4928 positions, below half.

8. For an actual race let $`A`$ be the rows, $`L>29`$ prime to $`D`$, $`n=L\max A`$. Take $`D([1,n]\setminus LA)`$ and all $`DLp/h`$ above. Pad to $`n-1`$ with distinct $`D(1+sn)`$, $`s\ge1`$. The inserted labels have reduced denominator $`h>1`$ relative to $`D`$, so there are no collisions. The edit count $`|A|-1`$ is independent of $`L`$. The retained speed $`D`$ and the four insertions with $`p=1`$ make the list primitive. Every surviving base admits the reduced missing-index representation of [Sharp §2](sharp.md). At its row $`d`$ the divisibilities $`h\mid a+Ld j`$ all give strict hits, so there are at most 4928 safe positions. At $`x=1/n`$ the grid and padding clear. Every inserted phase is $`p(1+nj)/(h\max A)`$. A nonintegral one is at distance at least $`1/(h\max A)>1/n`$, and an integral one requires $`h\mid1+nj`$. Conversely each such divisibility hits via a pair at $`d=\max A`$. Exactly 4928 lifts clear there by $`(n,D)=1`$. No assertion relies on a typical base, positive length, or a finite bound for the inverse problem.

9. **Limits.** The test in §§2–3 is only necessary for a general bad pattern. Failure of a row weighting to give a certificate does not construct one. The explicit simultaneous tiling in §7 supplies that separate step at 10005. The exact minimax sequence at general order and termination for general translation-invariant increasing families are still open here.

## More of the inverse problem

10. **All increasing translation-invariant requirements at the two early gaps.** Write $`C(H)=\{j\bmod D:h\nmid j\text{ for each }h\in H\}`$. For the criterion (U) of [Universal §1](universal.md) one has the following exact tests.
    * At 20 require both $`C(\{5\})`$ and $`C(\{4,10\})`$ to belong to the family. Indeed the capacity proof in [Orders §9](orders.md) guarantees a row without 2 and without at least one of 4,5. If 4 is absent every remaining order is a multiple of 5. If 5 is absent every remaining order is a multiple of 4 or 10. Conversely, a single pair $`(4,5)`$ on rows $`1,4`$ realizes the first shape throughout, and the powers-of-three pattern realizes the second throughout.
    * At 105 require all three $`C(\{p,q\})`$ for distinct $`p,q\in\{3,5,7\}`$. Some row omits at least one prime by [Orders §8](orders.md). All composite orders are redundant on adjoining the other two primes. Conversely take rows $`1,2,4,8,16,32`$. For order 3 use numerators $`2,8,32`$, for either 5 or 7 use $`4,32`$, retaining just the two desired orders. Each row receives both with at most five pairs in total.
    * At 10005 and 12765 membership of the unit set alone is necessary and sufficient, by the all-prime patterns and the unavoidable inclusion of every unit.

11. **Computable cost, even at general fixed order.** For a given family as above call a row bad when its shape is outside the family. Let $`\rho`$ be the infimum of pairs per row over finite nonempty lists of distinct bad rows, **without** imposing any limit on the number of pairs. The universal criterion is precisely $`\rho\ge1`$. If the unit set belongs to the family, no bad row is possible and the cost is infinite. Otherwise one row at 1 with all prime orders of $`D`$ witnesses finiteness (also the empty list of orders at $`D=1`$).

    Let $`s`$ be the number of primes less than $`D`$, and let $`t`$ be the largest possible exponent of such a prime in a multiplier $`m<D`$, or zero if none. For integer $`N\ge1`$ compute $`\rho_N`$ by finite minimization on products of those primes, with row exponents in $`[0,N-1]`$ and pair numerator exponents in $`[0,N-1+t]`$. Then

```math
\rho\le\rho_N\le(1+t/N)^s\rho.
```

    In particular this decides the universal requirement in finite time whenever $`\rho\ne1`$, for families given by a membership test. A counterpattern with fractional pair deficit at least $`\epsilon>0`$ implies a counterpattern with at most $`N^s`$ rows whenever $`(1+t/N)^s(1-\epsilon)<1`$.

12. To prove the bound, discard unused pairs. Every incidence $`p=dm`$ preserves the part of the integer outside primes less than $`D`$. Choose a block with fixed such part having ratio at most the total, and divide that common part out. This preserves incidences and legal coprimalities. Partition the exponent lattice into boxes of side $`N`$ with independent uniform integer shifts modulo $`N`$ in the coordinates. For each box containing rows, keep these rows and a copy of every pair serving at least one of them. The rows served by a fixed pair lie within an interval of span at most $`t`$ per coordinate. In one coordinate an interval of integer span $`u`$ meets on average $`1+u/N`$ blocks, by counting the internal cuts. Thus the expected total number of copies is at most $`(1+t/N)^s`$ times the pair count. Some partition and some nonempty box achieve the required ratio bound. Divide out the componentwise minima of row exponents in that box. Every retained pair is divisible by this factor. The normalized rows and pairs fit the stated bounds and all their incidences persist. Taking the infimum proves §11.

    This scheme does not itself terminate in general at equality. For example at $`D=20`$ requiring at least 14 positions, $`\rho_N=\rho=1`$ for every $`N`$, by the lower certificate and a single order-two blocker on one row. The lower approximations remain strictly below one. Thus a genuine equality case already occurs in the first gap.
