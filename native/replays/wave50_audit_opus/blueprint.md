# Wave 50A audit · First lonely laps

Independent referee report on the seven Wave 50A cards at base `1b7a178d13410a979d1fc69bc22875cd33802ce0`. Notation follows the source: $`D=k+1`$, $`d=1/D`$, time in slowest laps, $`S_k`$ the supremum of first arrivals, equal to infinity when some tuple is infeasible.

## Verdicts

| Claim | Verdict | Reason |
|---|---|---|
| `THM_W50A_FOUR` | AUDITED | Both bounds and unattainment confirmed |
| `THM_W50A_FIVE` | AUDITED | Both parts confirmed, no missing case near ratio 16 |
| `THM_W50A_SIX` | AUDITED | Every step confirmed, seven-adic step replayed by another method |
| `THM_W50A_WINDOW` | AUDITED | Every constant confirmed, constants now stated on the card |
| `THM_W50A_BOUND` | AUDITED-WITH-REPAIR | Finiteness stands. The sharper constant used an input missing from the card |
| `THM_W50A_DECIDE` | AUDITED-WITH-REPAIR | Procedure stands. Convention and adjoining lemma made explicit |
| `OPEN_W50A_GROWTH` | OPEN | Correctly left open |

No claim is falsified. The repairs change cards and dependencies, not proofs.

## Bundle integrity

All five digests match. The replay under `-OB` exits 0, as do the AST checker and the Markdown linter (276 expressions). The verifier contains six division expressions. A runtime trace of all 86 executions found a `Fraction` operand and result each time. It imports only `fractions` and `itertools`, with no square root or `math` call. None of the ten new claim, object and example IDs occurs at the base commit.

## FOUR · `THM_W50A_FOUR`

Step 1 [no inputs, components]: In units of $`1/a`$ laps two consecutive $`r`$-intervals leave a closed gap $`3/(5r)`$, longer than any $`s`$-interval. A component therefore has at most one $`r`$-interval and one flank on each side. Two flanks need $`s>3r/2`$. Coverage of closed gaps by open intervals makes every inequality strict, so equality cases are excluded.

Step 2 [large ratios]: Suppose arrival is after $`2/3`$ and $`a\ge8`$. Full gaps run from $`M`$ through $`P\ge2M`$, since $`4M/3\ge52/15`$ for $`M\ge3`$ and $`P\ge4`$ at $`M=2`$. The phases $`z_m=\{mh\}`$ increase by $`h`$ without wrapping. In each of the three flank patterns the bounds give

```math
2z_M-z_P>\tfrac25h>0,\qquad\text{but}\qquad z_P-z_M=(P-M)h\ge Mh\ge z_M.
```

This contradiction has no upper limit on $`a`$ and no hypothesis on $`b/a`$ or $`c/b`$. In particular it covers $`a>20`$ with $`b\le20a/3`$. The replay also tests 19359 integer tuples with a ratio at or beyond 8, 13 or 32, including exact ratios 20, 21, 25, 40, 100 and 1000.

Step 3 [remaining ratios]: For $`27/10\le a<8`$ one full gap gives $`b/a<14/9`$, $`c/a<4`$, hence $`b<13`$ and $`c<32`$. For $`a<27/10`$ the shortest possible longest segment is $`11/75`$ at $`a=30/13`$, giving $`b<70/11`$. A separate grid of mesh $`1/20`$ leaves a gap of at least $`10/69>1/16`$, confirming $`c<32`$.

Step 4 [chain search]: Endpoint constraints are strict ratio bounds, so multiplicative closure decides feasibility of each chain. A new search recomputes the closure from scratch at every node, allows jumps by all speeds and uses no index cap. It visits 759 nodes and returns supremum $`31/45`$ laps. Every endpoint is strictly below its bound. Arrival is therefore strictly below $`31/45`$, also for real speeds, and exists for every tuple.

Step 5 [sharpness]: For $`(11n,24n+1,36n+1,99n+1)`$ all overlaps, increases and final clearances are positive affine forms for $`n\ge2`$. The tightest overlap is $`18n-18>0`$, so $`n=1`$ is rightly excluded. The first arrival is $`341n/(5(99n+1))`$, increasing to $`31/45`$.

## FIVE · `THM_W50A_FIVE`

Step 1 [family]: The 13 endpoints and four final clearances are certified by affine coefficients for all $`n\ge1`$. The limit is $`25\cdot9139/(6\cdot26455)=95/66`$ and the largest ratio is $`5+1/(9139n)`$. This proves the unrestricted lower bound.

Step 2 [ratio below 16]: The only initial data are the order and strict bounds $`v_i/v_1<16`$, so no smaller case is omitted. The index condition $`6n-1<16\cdot95/11`$ gives $`n\le23`$, inside the source range 29. The new search returns 3333 nodes and $`95/66`$. Slow endpoints are $`1,7,13`$ in sixths of a lap and miss $`95/11`$, so the bound is unattained.

Step 3 [boundary]: Repeating the search with ratio below 20 visits 6692 nodes and returns the same supremum. The hypothesis 16 is thus not a hidden transition. This remark is not added to the card.

## SIX · `THM_W50A_SIX`

Step 1 [uses `INPUT_SIX_SPEEDS`]: A list of at most five speeds with maximum exactly $`1/7`$ has finitely many feasible times modulo one, all rational. Adjoining a large common multiple of their denominators would give at most six speeds of maximum below $`1/7`$. Hence all such lists are strict.

Step 2 [five units]: If every peak had three contacts, the times $`1/7,2/7,3/7`$ for six units would need nine contacts but have six. At most three units leave a free shift by sevenths. At a peak $`l/(7g)`$ contacts are multiples of $`g`$ and $`7\nmid g`$. At most two of seven shifts are feasible and one vanishes, so four must be blocked, forcing three multiples of $`g`$, two outsiders and one nonunit $`W`$.

Step 3 [outsider classes]: Enumeration over a phase grid meeting every cell recovers exactly $`(1,1),(1,2),(3,3)`$ and the band $`1/7<\|vm/g\|<2/7`$ in the last case. The order comparison is checked through 399 and follows from error $`2/N`$ beyond 14. Equality forces orders two and four, hence $`g=4`$ by primitivity.

Step 4 [seven-adic exclusion]: For $`s=1`$ there are 0, 0, 12 lifts modulo 49, and the 12 fail after a half shift, valid because $`g=4`$ makes only outsiders odd. For $`s=2`$ a complete enumeration modulo 343 has no cover. For every $`s\ge2`$ the relaxed digit problem was solved on the common refinement by matching pairs of masks instead of subdividing boxes. No cover exists through $`L=11,6,10`$.

## WINDOW · `THM_W50A_WINDOW`

Step 1 [infinite branch]: At a lifted peak $`u>0`$ a higher faller $`j`$ and lower riser $`i`$ require $`u/(1+x_i/q)\le s\le u/(1+x_j/q)`$, which is empty. Compactness excludes the rest of each bounded window. The witnesses $`a_i(q+x_i)`$ are integers, so there is no real-to-integer gap. As a test at radius $`1/3`$, the order $`1<2<4`$ on $`(1,2,4)`$ is destructive and arrivals grow through $`1714669/6406`$ laps at $`q=3200`$.

Step 2 [approximation]: With $`r`$ independent small rows the correction is at most $`r!B^{r-1}\epsilon\le A\epsilon<1/2`$, so $`r<k`$ and $`H`$ contains a positive rational vector. The adjacent-direction argument works for parallel unequal forms because it uses directions, of which at least two exist.

Step 3 [average]: The triangle density has transform $`\mathrm{sinc}^2(U\xi)`$. Every row in the span is orthogonal to $`x\in H`$ and contributes nonnegatively even if its value on $`v`$ is not small. The two error terms are at most $`b^k/8`$ and $`b^{2k}/16`$. Exact piecewise integration in dimensions two and three agrees, and a point off $`H`$ gives average zero, confirming that the condition is needed.

Step 4 [one direction]: Here $`\lambda\ge1/(2A)`$, a strict maximum exceeds $`d`$ by at least $`1/(2DA)`$ and the error $`2A^2\epsilon=1/(50DA^2)`$ costs at most half of it. In the equality case contacts move by less than $`1/(DA)\le1-2d`$ in allowed directions and noncontacts start at least $`1/(DA)`$ from the boundary. All 1014 orders of six tight tuples pass this translation exactly.

## BOUND · `THM_W50A_BOUND`

Step 1 [uses `THM_W50A_FOUR`, `THM_W50A_WINDOW`, `INPUT_SIX_SPEEDS`]: WINDOW at $`k=5,D=7,\gamma=2/35`$ has only strict tests by SIX Step 1. It returns the margin $`\gamma_6=\min(b_5,1/(28A_5))`$ for all lists of at most five speeds.

Step 2 [uses `THM_W50A_SIX`, `THM_W50A_WINDOW`, `INPUT_SIX_SPEEDS`]: At $`k=6`$ the literature input excludes deficits and a simple peak excludes destructive orders. Therefore $`S_6\le U_6`$ with $`2^{34694}\le U_6<2^{34695}`$. The four listed dependencies are complete for this statement.

Step 3 [repair, uses `INPUT_FIVE_SPEEDS`]: The constant $`2^{1320}`$ needs clearance $`1/6`$ for five speeds, giving $`\gamma_6=1/42`$ and $`2^{1319}\le U<2^{1320}`$. The source cites this through prose in Wave 44C, whose card contains only Rifford's Theorem 1. It is a published theorem of Bohman, Holzman and Kleitman, but had no card and was absent from `depends_on`. The existing `INPUT_TWELVE_SPEEDS` also implies it, at the cost of a far stronger computer-assisted premise. The audit adds `INPUT_FIVE_SPEEDS` as unaudited literature and separates `THM_W50A_BOUND_DIRECT`. Its deduction is audited and its only unaudited premise is that input. Finiteness of $`S_6`$ does not depend on it. The source remark $`S_5\le11/6`$ also rests on uncarded literature and is not promoted.

## DECIDE · `THM_W50A_DECIDE`

Step 1 [lemma made explicit]: If $`j<k`$ and a list of $`j`$ speeds has maximum at most $`d`$, then $`S_k=\infty`$. A deficit survives padding. At equality first adjoin a new common multiple of the contact denominators. This elementary lemma uses neither `THM_W50A_SIX` nor `INPUT_SIX_SPEEDS`, so the single dependency `THM_W50A_WINDOW` is complete.

Step 2 [termination]: There are $`k-1`$ stages, each over finitely many lists of height at most $`A_j`$, finitely many rational peaks and, at the last stage, $`k!`$ orders. No quantifier elimination or limiting compactness enters the algorithm. Failure of ordinary clearance is counted as infinite, hence the result is independent of the conjecture.

Step 3 [explicit estimate]: Put $`L_j=\log(2D/\gamma_j)`$. Since $`32j\le(4D)^2`$ and $`400D\le(4D)^3`$, one gets $`\log A_j\le3j^2L_j`$, $`L_{j+1}\le4j^2L_j`$ and $`\log U_j\le14j^2L_j`$. With $`L_2\le\log(4D^2)`$ this proves on the finite branch

```math
S_k\le U_k\le(4D^2)^{14k^2\,4^{k-2}((k-1)!)^2}=\exp(\exp(O(k\log k))).
```

The replay checks each recursion exactly for $`2\le k\le5`$. Assuming ordinary clearance for $`k-1`$ speeds, $`\gamma=1/(k(k+1))`$ indeed gives $`\exp(O(k^2\log k))`$.

## GROWTH · `OPEN_W50A_GROWTH`

The dependency on `THM_W50A_DECIDE` records context and is harmless on an open card. No lower bound in the wave diverges, and none is claimed.
