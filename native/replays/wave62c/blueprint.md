# Wave 62C — Two arbitrary displacements at six speeds

Step 1 [definitions]. For six distinct positive integer speeds let $`L(V;\alpha)=\max_{t\in\mathbb R/\mathbb Z}\min_i\|v_it+\alpha_i\|`$, with distance to integers.
Assume at most two nonzero starts after translating time. Pad to two movers, call the others stationary and divide speeds by their gcd by surjectivity.
We prove $`L\ge1/7`$. Good means at least this threshold. Sign changes of a row and its start together preserve goodness.
Global reversal of the starts preserves the maximum. We retain the relative sign of the two starts.

Step 2 [diagnostics]. `screen` checks strict clearance at some $`i/840`$ in 2695275 cases with four stationary speeds from 1 through 12,
two further speeds from that range or 37,40 and independent starts $`j/24`$ for $`1\le j\le11`$. This supplements the unshifted oracle.
Reflection alone cannot fill the square. In eighths the symmetric phase pairs $`(0,4),(4,0),\pm(2,-2)`$ pass the whole quarter grid but miss $`(1,1)`$ by `fold_screen`.
Indeed fix any finite start grid and take $`r=1/7`$ and $`0<\epsilon<r/4`$ below one third of every nonzero coordinate distance to zero.
For a grid point with nonzero first start use first raw phase $`\pm(r-2\epsilon)`$ pointing along its centered representative and set the other final phase to half.
Swap coordinates if needed. For the origin use raw phases $`\pm(r+\epsilon/2)`$ of opposite signs.
Include the negatives. Every assigned test passes strictly but every pair fails at $`(\epsilon,\epsilon)`$.
These open conditions can even be realized on a symmetric time subset for speeds $`1,N`$ with large $`N`$, fixing each second phase and rounding the first within $`1/N`$.
This obstruction concerns arbitrary symmetric subsets. We exploit the four stationary constraints below.

## Translation masks

Step 3 [uses Step 1, THM_W56D_TWO_FIVE]. With no multiple of seven some nonzero seventh works since each mover loses at most two choices.
With at least three multiples, at most five by primitivity, clear them by the cited theorem padding to five. Each outsider loses at most two of seven translates.
Hence there are one or two multiples. Call multiples of 49 heavy. All remaining rows are light.

Step 4 [uses Step 3]. At base time $`y`$ translate by $`ir/49`$ with a common unit $`r`$. For signed light speeds $`W`$ the slopes $`T=rW\bmod49`$ can be centered positive by signs.
`key` minimizes the sorted list over units, so starts at 1 and only inverses of unit entries need testing. `keys` enumerates multisets with this anchor and the specified cap on multiples of seven.
A phase in closed cell $`[x,x+1]/49`$ passes throughout for digits $`i`$ with $`7\le(x+iT_j)\bmod49<42`$ by `cells`.
For a stationary zero phase `good` takes the union of the two adjacent masks to include both boundaries.

Step 5 [uses Step 4]. With arbitrary offsets translate first to put the anchor in cell zero. Call a label tuple missed if the digit masks have empty intersection.
At a failure every choice of incident cells is missed whenever all heavies pass. Equal slopes retain their phase differences, and coincident phases can take identical labels.
`forbidden_table` indexes bits by the last two labels. For each byte of the prefix intersection remove all pairs passing any set digit.
Intersecting the seven tables leaves exactly the missed pairs in `pairs` and `covers`. These mask routines adapt the Wave 56D replay.

## No heavy row

Step 6 [uses Steps 3–5]. `no_heavy` normalizes the four stationary slopes alone, 825 keys, then takes both mover slopes in sorted order from 1 through 24.
At base time zero use `good` for stationaries. By reversal the first mover needs only labels 0 through 24 and the second all 49.
There are 8048 misses on 951 assignments. With six different slopes lift to 343, adding multiples of 49 independently except on the stationary anchor.
The unit scaling can be lifted to restore the signed anchor to 1 by an additional unit congruent to 1 modulo 49.
`refine` and `lift` require the left phase numerator modulo 343 between 49 and 294 inclusive, lowering the upper bound by seven on each mover to allow the full cell.
The only miss has unchanged slopes $`(1,3,4,11,5,7)`$ and labels $`(2,1)`$. All 49 subboxes of side $`1/343`$ pass on the same grid.

Step 7 [uses Steps 4–6]. For the other misses normalize all six slopes together, giving 565 keys. At any repeated slope choose time to make the two phases equal.
Their signed speeds differ, and equality persists on all translates. Delete one and test the five remaining slopes for arbitrary offsets.
With two multiples of seven choose the digit modulo seven to clear both, then each of three units loses at most two of the seven lifts.
Otherwise the normalized five must occur among the missed keys of Step 10. Requiring this for each possible deletion leaves 23 keys by `tied`.

Step 8 [uses Steps 5,7]. Each has $`k=3`$ or 4 copies of slope one. Collide the least and greatest signed speeds among them, of difference $`D`$, and delete one.
In every missed box anchored at the other, a remaining copy has centered label magnitude at least 14 for three copies, 12 for four, checked with that copy ordered second.
This applies to each interior speed by permutation. Its phase difference from the anchor therefore has distance at least $`13/49`$ or $`11/49`$ respectively.
Over all collisions this difference ranges on a translated grid of order $`d`$ equal to the reduced denominator of its speed difference divided by $`D`$.
Here $`d\ge2`$ and some distance is at most $`1/(2d)`$. Three copies are impossible and four force both interior speeds to be the midpoint.

## Heavy rows and projections

Step 9 [uses Steps 3–5]. Two heavies pass together on measure at least $`3/7`$. Among 506 four-unit keys `four_lights` finds seven with misses.
All have two initial ones. Their phase difference is uniform in time and belongs on heavy success to the union of $`[i-1,i+1]/49`$ over second labels $`i`$.
This has length below $`3/7`$ except for four ones, when every pair difference must lie in $`A_5=([6,15]\cup[20,29]\cup[34,43])/49`$.
Among the three positive differences from the smallest signed speed choose two with ratio other than three, reducing to coprime $`a>b`$.
For $`a\ge14`$, condition on the phase of frequency $`a`$. The other lies on a translated grid of order $`a`$, so joint probability is at most $`(27/49)(27/49+3/a)<3/7`$.
For smaller pairs fix the first offset by time translation. In units $`1/(49ab)`$ both inverse images at zero offsets have integral endpoints.
Overlap varies linearly between integral translations, so `four_lights` tests all shifts through one period $`49a`$ of the second. Every overlap is below $`3/7`$.

Step 10 [uses Steps 3–5]. One heavy of speed $`H`$ passes on measure $`35/49`$. Of 4048 five-light keys `one_heavy` finds 405 with misses.
For any integer row $`c`$ with $`49\mid c\cdot T`$ the phase combination is invariant under digit translation.
On missed labels $`x`$ its range is contained in the union of intervals starting at $`c\cdot x+\sum_{c_i<0}c_i`$ of length $`\sum|c_i|`$ in forty-ninths.
If this covers fewer than 35 unit cells modulo 49, uniformity forces $`c\cdot W=0`$. The common starting correction can be ignored in counting.

Step 11 [uses Step 10, THM_W56D_TWO_FIVE]. For the seven distinct-entry keys `distinct` tries coefficients from $`-4`$ to 4 of total absolute value at most seven.
Keep independent forced rows by eliminating successive pivots. Rank five is impossible. Otherwise four independent rows annihilate $`T`$ exactly and $`\max T\le8`$.
Thus $`W=\lambda T`$ with integral nonzero multiplier. Clear the five at $`1/6`$ by the cited theorem, undoing signs.
Primitivity gives $`\gcd(\lambda,H)=1`$, so for $`|\lambda|\ge2`$ the heavy can pass among translates by multiples of $`1/|\lambda|`$.
Otherwise adjust time by at most $`1/(7H)`$, costing at most $`8/343<1/42`$.

Step 12 [uses Steps 5,10]. For repeated entries with fewer than four ones try each equal-slope difference in Step 10.
Every remaining key has $`k`$ initial ones, with counts 10,23,1 for $`k=3,4,5`$. Use only these tied phases at heavy-good times.
In `cluster` their labels after the anchor have maximum at least 21,28,35 respectively. Permute ties to anchor at the start of a shortest containing arc.
Thus their largest cyclic gap is at most $`B/49`$, with $`B=29,22,15`$ respectively, since the anchor costs at most one label unit.
At any collision of two tied rows place them first with labels zero. Every difference between the remaining points including the retained anchor lies in the corresponding closed set below.
`cluster` checks both unit cells around each label difference. The second row of the display applies when the fifth slope is two, the third otherwise for four ties.

```math
\begin{aligned}
  49A_3&=[20,29],\\
  49A_{4,2}&=[13,15]\cup[20,22]\cup[27,29]\cup[34,36],\\
  49A_{4,*}&=[13,20]\cup[29,36],\\
  49A_5&=[6,15]\cup[20,29]\cup[34,43].
\end{aligned}
```

## Collision orders

Step 13 [uses Step 12, THM_W52B_TRANSLATION_GAMMA, THM_W54A_FIVE]. Let $`D`$ be the diameter of the tied signed speeds.
At some time the gap reaches $`3/4,5/8,1/2`$ respectively. For three collide the extremes and use Step 8 to bring the third within a quarter.
For four and five use the cited minimum half-gap bounds. Moving time to clear the heavy costs at most $`D/(7H)`$ in gap, by subtracting the common motion of the least speed.
Indeed the occupied arc expands by at most that much. If $`H\ge D`$ the resulting gap exceeds $`B/49`$ in each case.

Step 14 [uses Steps 12–13, OBJ_W62C_COLLISION]. Write $`H/D=h/b<1`$ reduced. Index extreme collisions by steps $`1/D`$.
Relative to the least speed, interior slopes divided by $`D`$ are distinct fractions strictly between zero and one.
Let $`M`$ be the lcm of their denominators and $`b`$. Choose a unit $`r\bmod M`$ lifting $`h\bmod b`$ by CRT.
Reindex collision numbers by multiplication by $`r`$, dividing the fractions modulo one by that unit. Heavy phases now advance by $`1/b`$.
Choose the origin so indices $`j\bmod b<\lfloor5b/7\rfloor`$ are heavy-good, since a closed good arc has length $`5/7`$.

Step 15 [uses Step 14]. For each reindexed fraction and each positive difference, say $`a/d`$ reduced, the progression of step $`a/d`$ must lie in the applicable $`A`$ on those indices.
Unless a full translated grid of order $`d`$ fits, some class modulo $`d`$ is outside. All its heavy phases must be bad, forcing $`b\mid d`$ since a nontrivial grid cannot fit in length $`2/7`$.
Full orders above one are only 2,3 for five ties and none otherwise. The gap around zero excludes orders at least five and `orders` checks 2 through 4.

Step 16 [uses Step 15]. For nonfull orders and $`b=2,4`$ each required class modulo $`b`$ gives a full grid of order $`d/b`$, hence $`d\le3b`$.
Otherwise the required fraction is at least $`3/5`$ by the floor formula (check through eight, then use $`5/7-1/b`$).
For $`d\ge62`$ the grid fraction in $`A`$ is at most its length plus its number of components divided by $`d`$, strictly below $`3/5`$ in all four cases.
Some order is nonfull since three distinct fractions of orders 2,3 would include a difference of order six. Thus `orders` safely uses bounds 62 on both denominators.

Step 17 [uses Steps 14–16]. For each candidate order first check enough grid hits, then test each coprime numerator on the required indices.
Slide to a left endpoint of a component while preserving the hits, possible by closedness. With index $`i`$ there at $`z/49`$, test $`49(j-i)a+zd`$ in $`49dA`$ modulo $`49d`$.
Enumerate subsets of the required size with all positive differences admissible. Undo the reindexing by multiplying by $`r`$ modulo one for each possible numerator $`h`$.
In time units giving integral frequencies these yield endpoints $`0,M`$, interior list $`P`$ and heavy frequency $`J=Mh/b`$.
This rescaling uses time increment $`M/D`$ per new unit and subtracts common motion only from the tied phases.

Step 18 [uses Step 17]. `finish` takes time zero at the chosen collision. The interior phases have distinct nonzero floor labels in forty-ninths by Step 12.
Their labels with zero have maximum cyclic gap at most $`B`$ by rounding down. At other required collisions $`j/M`$ keep only boxes whose lower endpoints have gap at most $`(B+1)/49`$.
Indeed moving points forward by at most one label unit can shrink a gap by at most one unit.
In display order the counts of frequency lists are 1,0,2,237 and the counts of remaining boxes summed over lists are 10,0,252,448.

Step 19 [uses Step 18]. At times $`j/(49M)`$ take the lower endpoints with both extreme phases included.
Whenever the gap exceeds $`(B+1)/49`$ collect $`Jj\bmod49M`$. To fail, all collected values must fit in an arc of length $`14M`$ by heavy badness.
Starting such an arc at a collected value suffices. No box passes this necessary test, completing the one-heavy case.

Step 20 [uses Steps 3–19]. This proves `THM_W62C_TWO_SIX` for the full two-offset torus after a common time translation. Equality occurs for speeds 1 through 6 at zero starts by the shortest gap among $`0,t,\ldots,6t`$ and time $`1/7`$.
Two displacements for larger sets remain outside its scope.
