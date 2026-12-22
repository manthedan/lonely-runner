# Wave 60D — Two half starts at six and the first escape from exceptional grid translates

Step 1 [definitions]. For distinct positive integer speeds $`v_i`$ and starts $`\alpha_i`$ modulo one, a good time satisfies $`\|v_it+\alpha_i\|\ge1/q`$ for all rows, with distance to integers.
We may translate time, divide speeds by their gcd, or permute rows. At zero and half starts we may sign speeds independently and reverse time.
On a grid of denominator $`M`$, multiplying speeds by a common unit modulo $`M`$ permutes the times. Indices in the replay start at zero.

## Four stationary rows and two movers at one half

Step 2 [uses Step 1, THM_W56D_TWO_FIVE]. Take six primitive speeds and $`q=7`$. Without a stationary multiple of seven, some nonzero seventh works since each mover spoils at most two choices.
With at least three multiples, clear them by the cited theorem, padding to five. At most three outsiders each spoil at most two of seven translates.
Assume henceforth one or two multiples including a stationary one. First suppose no stationary multiple of 49.

Step 3 [uses Step 2]. At 49 normalize one stationary unit to 1. Center residues up to sign. The other three stationary entries are a multiset from 1 through 24 and the two movers from 0 through 24.
After the divisibility filters, intersect good time masks up to reflection. On a miss keep the least tuple after all stationary unit normalizations and sorting within starts.
Lift to the next power by adding every multiple of the old modulus independently except on the anchor 1. A unit restoring that anchor lifts the identity, so these cover all possibilities.
The counts of missed keys in `small` are 162 and 3378 at 49 and 343 respectively.

Step 4 [uses Step 3]. In each template the last two entries move. Of the 3378 keys modulo 343, 3318 admit $`C=(1,6,1,2)`$ with two omitted stationary rows, one divisible by seven.
Templates describe signed residues after a unit scaling. Of the remaining keys, 42 admit $`(1,12,20,1,2)`$ or $`(1,3,4,1,3)`$ omitting a stationary multiple of seven.
For the other 18, try all lifts to 2401 as above. For each of 15 misses minimize the maximum centered residue and then the tuple over all unit scalings and sorting.
Each resulting full template has first entry a unit and a repeated entry. These tests are in `classify`, `template`, `shallow`.

Step 5 [uses Step 4, OBJ_W60D_SPLIT]. For a repeated-entry template modulo $`m=343`$ or 2401, fix the signed rows. At every higher power normalize the first to $`C_0`$ by a unit.
The last matching power $`M\ge m`$ exists since indefinite matching would force equal absolute speeds by cross multiplication. At $`7M`$ write the residues as $`C+Me`$, $`e_0=0`$.
Test grid times $`i/m+\ell/(7M)`$, $`0\le i<m`$, $`1\le|\ell|\le3`$ on the normalized speeds. Form the mask $`S`$ of indices satisfying on every tracked row

```math
\left\|C_j i/m+\ell e_j/7+\alpha_j\right\|\ge 1/7+C_j/(2m).
```

Step 6 [uses Step 5]. The omitted correction is at most $`3C_j/(7M)`$. Only the products with the digits enter the mask, so normalize the first nonzero digit to 1 and use multipliers 1,2,3 up to reflection.
The actual multiplier is the centered representative undoing that normalization. In `splits` all full templates have a nonempty mask for some multiplier for every split.
For an omitted row of centered slope $`v`$ modulo 343 put $`g=\gcd(v,343), D=343/g`$. At any fixed offset the bad labels $`iv/g\bmod D`$ fit in $`2D/7`$ consecutive positions.
Here $`49\nmid v`$ by Step 2 and the stationary hypothesis. The masks in `gaps` complement every such block. For the omitted multiple use all slopes divisible exactly once by seven.
For both five-entry templates of Step 4, `five_tail` finds a multiplier whose mask meets every such complement, for each split.

Step 7 [uses Steps 4–6]. In the four-entry case maximize $`M`$ over all matching choices with a stationary multiple of seven omitted. Call that multiple $`H`$ and the other omitted row $`V`$.
For a mask $`S`$ let $`N`$ be its minimum remaining size after deleting a block for $`H`$. For every centered slope of $`V`$ except 1,2,6, test if some multiplier gives $`N`$ larger than the maximum loss to $`V`$ on $`S`$.
Only slope 3 with normalized digits after the anchor $`(1,j,j)`$, $`j=1,3,5`$, needs more. In each case some mask meets every intersection of both complements by `core`.

Step 8 [uses Steps 5–7]. Suppose $`V`$ matches $`c=1,2,6`$ through $`M`$. Insert it in sorted stationary order, keeping the old anchor. Test all splits of the five entries against $`H`$.
For $`c=1`$ the surviving digits after the anchor are $`(1,0,0,0),(1,6,1,2)`$, for $`c=2`$ only $`(1,0,0,0)`$, for $`c=6`$ only $`(0,1,0,0),(1,0,0,0)`$.
In each, dropping the changed extra row or swapping equal stationary entries gives a four-entry match through $`7M`$. For $`(1,6,1,2)`$ as digits, reanchor at the second 1 since the digits there and on the last three rows are proportional to their entries. This contradicts maximality.

Step 9 [uses Steps 5–8]. If the slope is 1, 2 or 6 but fails to match through $`M`$, let $`B\ge343`$ be the last matching power for $`V`$, so $`7B\le M`$. Add $`j/(7B)`$, $`-3\le j\le3`$, to each test.
The four tracked errors still fit since $`3/(7B)+3/(7M)\le24/(49B)`$. For each fixed index, the extra row has nonzero next digit after $`B`$, so moves by sevenths in some order plus errors at most $`3c/(7B)`$.
It loses at most three choices since $`2/7+6c/(7B)<3/7`$. For each split `core` finds $`7N>3|S|`$ for some multiplier. Counting pairs of indices and choices gives a witness.

## A stationary multiple of 49

Step 10 [uses Step 2]. Call multiples of 49 heavy. For the other signed speeds $`W`$ take the least sorted centered list $`T=rW\bmod49`$ over unit scalings, with signs chosen accordingly.
It starts at 1, so inverting each unit entry suffices. Choose a base time $`y`$ passing the heavies at the required multiples. At $`ny+ir/49`$ the light phases are
$`nX+(1-n)\alpha+iT/49`$, $`X=Wy+\alpha`$. Translate $`y`$ by a digit to put $`X_0`$ in $`[0,1/49]`$, preserving the heavy tests.

Step 11 [uses Step 10]. Label phases by closed cells $`[x,x+1]/49`$. A digit passes a cell throughout if $`7\le(x+iT_j)\bmod49<42`$.
At multiple $`n`$, intersect digit masks from label $`\lfloor s/2\rfloor`$ through $`\lfloor(s+2n-1)/2\rfloor`$ modulo 49, where $`s=2nx+98(1-n)\alpha_j`$. These cover the whole image.
Enumerate misses at the first multiple with anchor label zero. For five lights, `forbidden_table` indexes bits by the last label pair and removes pairs passing any prefix digit.
Intersect the seven tables for successive bytes of the three-row mask. These cell routines adapt Wave 56D.

Step 12 [uses Steps 10–11]. Two heavies leave four unit slopes. Seek heavy clearance for multiples 1 through 3. For two stationary heavies of equal seven-adic valuation $`a`$ take $`y=7^{-a-1}`$.
For valuations $`a>b`$ choose a unit numerator over $`7^{a+1}`$ putting the lower-order phase at $`1/7+7^{b-a-1}`$ by modular inversion.
For a stationary and a moving heavy divide the pair by its gcd for choosing time, writing $`h,w`$ respectively. For $`w\ge4`$ choose $`y=j/w`$ with $`hj\bmod w\in[w/7,2w/7]`$, possible directly through 6 and by length thereafter.
For $`w\le3,h>w`$ take $`1/(7h)`$ since $`3w/(7h)\le9/28`$. For $`(1,2),(1,3),(2,3)`$ take $`1/6,2/9,1/9`$. Scale time back.

Step 13 [uses Steps 11–12]. Of 506 keys seven have misses at the first multiple. Test every one- or two-mover assignment. Only $`(1,1,2,6)`$ with movers $`(0,2)`$ or $`(1,2)`$ retains misses through three, 12 each.
For that key every first-multiple miss has second label 24 or 25. Thus the signed difference $`D`$ of the first two speeds satisfies $`\|Dy\|\le3/98`$ since the starts differ by half.
Instead choose $`y`$ clearing both stationary heavies and $`D\ne0`$ at the first multiple by the union bound $`6/7<1`$. Anchoring preserves the difference modulo one.

Step 14 [uses Steps 10–11]. A single heavy, necessarily stationary, $`H`$ leaves five slopes, at most one divisible by seven. Among 4048 keys there are 3523336 first misses across 405 keys.
Put movers first among ties before anchoring. When every slope is 1 use $`Hy=1/7`$ and multiples through six, leaving no misses.
Otherwise take $`Hy\bmod1\in[1/7,6/35]`$ and multiples through five. The 45 remaining assignments all have a moving anchor with one or two stationary ties.
In every remaining box some such tie has label $`x`$ with $`|2x-49|\le5`$, forcing $`\|Dy\|\le1/14`$ for its nonzero signed difference from the anchor.

Step 15 [uses Step 14]. Take uniform time conditioned on that heavy interval. Write $`|D|/H=a/b`$ in lowest terms. For fixed heavy phase $`x`$ the images form the uniform grid $`(ax+j)/b`$ modulo one.
For $`b\ge3`$ the probability of the forced event is at most $`(1+\lfloor b/7\rfloor)/b\le1/3`$. For smaller denominators it equals $`1/b`$ times the fraction of $`[a/7,6a/35]`$ within $`b/14`$ of integers.
By full periods and a remainder this is at most $`1/7+5/a`$. For $`a\le35`$, `masses` bounds it by $`5/13`$ except at ratio 6 where it is $`7/12`$.
Equal ratios give identical events. Since $`7/12+5/13<1`$, two cannot cover. This completes the two-half case.

Step 16 [uses Steps 2–15, THM_W56D_ONE_SIX, THM_W39B_ONE_DEFECT_FOLD]. Holding one half start fixed, the other coordinate clears at zero and half. The fold cap of $`1/4`$ proves `THM_W60D_HALF_REAL_SIX` for any real value of that coordinate.

## Exceptional lifts and a sharp obstruction to continuous windows

Step 17 [uses Step 1, OBJ_W48A_EXCEPTIONAL_PAIRS]. Use any E1–E4 box on a complete system of nonzero residues modulo $`q=md`$, with $`m=4`$ in E1–E2 and $`m=6`$ otherwise.
Both movers are multiples of $`d`$ and their centers $`c`$ are signed halves or quarters for $`m=4`$, signed sixths or thirds for $`m=6`$, with starts within $`1/q`$ of the centers.
Let $`z`$ be the least stationary multiple of $`d`$. Define $`X`$ as the least $`|x|`$ giving a good time $`r/d+x/(qz)`$ for any integer $`r`$, including zero, or infinity if none exists.

Step 18 [uses Step 17]. Here $`d>1`$ may be composite. Choose $`1\le B<m`$ coprime to $`d`$. Require $`\|v/(Bz)\|\ge1/q`$ on stationary multiples and $`\|v/(Bz)+c\|\ge2/q`$ on movers.
Take $`x=q/B`$. Among nonmultiples, exempt every $`v`$ with $`\|v/z\|\le(m-B)/q`$. For unit $`r`$ and nearest integer $`j`$, the phase $`rv/d+j/B`$ is nonintegral by coprimality.
Its distance is at least $`1/(Bd)`$, sufficient after the error $`(m-B)/(Bq)`$. Every other nonmultiple of order $`e`$ modulo $`d`$ costs at most $`1/\varphi(e)`$.
Indeed a bad arc contains at most one translated grid point of spacing $`1/e`$, and units reduce uniformly onto units by prime powers and CRT.
If the costs sum to less than one, a common time works for the whole box. For prime $`d`$ this permits $`d-2`$ unrestricted outliers and no diameter bound in any residue class.

Step 19 [uses Step 17, OBJ_W60D_WINDOW]. Now take prime $`d\ge31`$, $`B=m-1`$, $`0<\eta\le1/(100m^2)`$. Require every multiple of $`d`$ to have $`|v/z-1|\le\eta/q`$.
For each nonzero class $`a\bmod d`$ use one speed $`v_{j,a}`$ per layer $`1\le j\le m`$ with $`|v_{j,a}/z-j|\le\eta/q`$, except $`v_{m,1}=1`$. Require $`q/z\le\eta`$.
Define

```math
x_0=q/B,\qquad H=\max_{1\le j<B}\frac{m\lfloor jd/B\rfloor+1}{j}.
```

Step 20 [uses Step 19]. We prove $`X\le H+2\eta`$ for every such lift and construct lifts with $`X>H-m\eta`$ uniformly over the box.
Writing $`s_j=jd\bmod B`$, the gap from $`x_0`$ to term $`j`$ is $`(ms_j-B)/(Bj)`$. Thus $`1/B^2\le x_0-H\le1/B`$ by choosing $`s_j=1`$ for the upper bound.
In units of $`1/q`$ a nonmultiple in layer $`j`$ has phase $`mra+jx`$ up to error $`\eta`$ when $`0\le x\le x_0`$, except speed 1.
For unit $`r`$ and integer $`k`$ with $`d\nmid k`$, the required class for a hit near $`jx=mk`$ is $`a=-k/r\bmod d`$. For $`d\mid k`$ no nonzero class corresponds to that target.

Step 21 [uses Step 20]. Put $`x=H+2\eta<x_0`$. For $`j<B`$ the lower multiple $`m\lfloor jd/B\rfloor`$ is behind by at least $`1+2\eta`$ and the next is ahead by at least $`m/B`$.
For $`j=B`$ the only nearby target is $`q`$, excluded by Step 20. For $`j=m`$ take $`k`$ nearest to $`x`$, choosing $`r=-k\bmod d`$ if nonzero, otherwise 1.
Only that target can threaten. Its slot is absent or occupied by speed 1, which clears since $`x/z\le\eta`$ and $`r`$ is a unit.
For multiples of $`d`$ the raw phase differs from $`1/B`$ by at most $`(1/B+\eta)/q`$. Even after adding any center its distance before errors is at least $`1/30`$, enough since $`q\ge124`$.
This proves the upper bound for the entire box.

Step 22 [uses Steps 19–20]. For the lower bound it suffices to block positive offsets by stationary rows, by reflection. Offsets $`0\le x<1`$ lose to $`z`$, and $`r=0`$ loses to speed 1.
Take $`1\le x\le H-m\eta`$ and a unit $`r`$. If $`x\ge(q-1)/B`$, use the maximizing layer in Step 19 and $`k=\lfloor jd/B\rfloor`$.
Then $`jx-mk\le1-jm\eta`$ and $`jx-mk\ge1-j/B>0`$ so the corresponding row fails strictly.

Step 23 [uses Step 22]. Below $`(q-1)/B`$, survival requires every $`jx`$, $`1\le j\le B`$, to be at least $`1-\eta`$ from $`m\mathbb Z`$ by Step 20, since targets zero and $`q`$ already have distance at least one.
Thus the $`m`$ points $`0,x,\ldots,Bx`$ modulo $`m`$ have gaps at least $`1-\eta`$. Summing from zero to $`x`$ and on the complementary arc gives $`|x-h|\le B\eta`$ for some integer $`h`$.
It is coprime to $`m`$, since otherwise a multiple through $`B`$ comes within $`B^2\eta`$ of zero. Also $`1\le h<(q-1)/B`$ by denominator spacing.
Indeed equality at the upper end requires $`d\equiv1\bmod B`$, when $`s_j=j`$ makes $`H=(q-1)/B`$, excluded by the margin. Layer $`m`$ forces $`r=-h\bmod d`$ unless $`h=d`$, since $`mB\eta+\eta<1`$.

Step 24 [uses Step 23]. Write $`h=mk+s`$, $`s\in\{1,-1\}`$. Set $`a=-k/r`$, $`b=-(h-k)/r`$ modulo $`d`$. Here $`0\le k<d`$ and $`0<h-k<d`$.
Use slopes $`A_a=v_{1,a}/z`$, $`D_b=v_{B,b}/(Bz)`$, defining $`A_0=1`$ from $`z`$ when $`h=1`$.
The signed residuals $`s+(A_ax-h)`$ and $`-s+B(D_bx-h)`$ differ from $`s,-s`$ respectively by at most $`B^2\eta+\eta<1`$ by Step 23.
Hence simultaneous clearance requires $`s(A_a-D_b)\ge0`$. Impose the strict opposite inequality for each possible pair.

Step 25 [uses Step 24]. For $`h\ne d`$ the edges have $`a+b=1`$ modulo $`d`$ and $`ma=1-s/h`$. A repeated edge with opposite directions would require two such integers summing to a multiple of both $`d`$ and $`m`$, impossible below $`2q/B`$.
At $`h=d`$ the edges have $`a+b=0`$ and one common orientation. Together these are a subgraph of the path $`A_0,D_1,A_{-1},D_2,A_{-2},\ldots,D_{d-1},A_1`$.
Take increasing integer ranks along directed inequalities by deleting sinks, subtracting the rank of $`A_0`$. Use rank zero for other layers.

Step 26 [uses Step 25]. Choose arbitrarily large $`z`$ in any stationary multiple slot. Use representatives in $`[z,z+q)`$ for all multiple slots.
Give $`v_{j,a}`$ the slot $`jd+a\bmod q`$, keeping speed 1 in its slot. For rank $`P`$ choose the representative in $`[jz+2qjP,jz+2qjP+q)`$.
This realizes all strict orders and Step 19 for large enough $`z`$, proving the lower bound. Consequently the supremum of first escape tends to exactly $`H`$ as $`\eta\downarrow0`$ at each fixed prime.
Every sampling rule supported inside $`|x|\le H-m\eta`$ fails on these examples, even mixing arbitrary windows and all translates. The obstructed radius grows linearly in $`q`$.

Step 27 [uses Steps 18–26]. This proves `THM_W60D_WINDOWS`. For 48 cases across both moduli and all invertible residue classes modulo $`B`$, `windows` checks $`\eta=1/10000`$.
It rounds open stationary bad intervals inward to units of $`1/z`$ and verifies strict overlap through the lower bound for every nonzero translate. It tests the upper witness with doubled margins for movers.
Finally add $`izq`$ in each nonmultiple slot $`i\ne1`$ and check the witness of Step 18. Both results await independent review.
Unrestricted E1–E4 survival and two arbitrary real starts at six remain open here.
