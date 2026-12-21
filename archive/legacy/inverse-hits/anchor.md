# One list with a height bound

[Theorems](README.md) · [All roles](common.md) · [Anchor Lifts](../anchor-lifts/README.md)

## 1. Additional lists

The following statement removes the restriction on the shorter side for a single center in [Anchor Lifts, Theorem 1](../anchor-lifts/README.md#2-result). In particular this allows a target count much smaller than $`\sqrt N`$.

**Theorem 3.** Use all the hypotheses and notation of Anchor Lifts, and suppose $`L\le N^{1-\epsilon}`$. Then its conclusions hold with the following strengthening. Among the lists with $`L_i/A_i^2\lesssim L/A^2`$ let $`\mathcal Z`$ be any requiring $`\gtrsim N/L_i`$ hits at one center on every $`E_d`$. If $`\mathcal Z`$ is nonempty then $`J\lesssim1`$. We can require $`y=0`$ in (4) of that theorem for all these lists.

In the resulting integral progression with first step $`a'`$, there are $`\gtrsim L`$ distinct positive integers $`f\asymp_*L`$ such that **for each** $`f`$ every list in $`\mathcal Z`$ has $`\gtrsim N/L`$ labels on that axis divisible by $`a'f`$.

**Corollary 4.** The equivalence in Theorem 1 holds assuming its table only for the first role and allowing $`1\le h_i\le N^C`$ in the remaining roles. Moreover in the necessary implication we can impose additional raw or single-center conditions on (1), with arbitrary positive integer speeds in lists of size at most $`N`$. For each such additional list take $`A_i,M_i,L_i`$ as in Theorem 1 with $`\sigma_i\lesssim\sigma`$, without changing the definition of $`\sigma`$. Require $`\gtrsim N/L_i`$ hits at all times in (1), counting all hits or just those at one center as specified.
Then each additional list also has $`L_i\asymp_*L_1`$, $`A_i\asymp_*A_1`$ and $`\gtrsim N`$ labels in the same progression (2), with no restriction on their second coordinates for raw counts. All additional single-center lists obey the stronger conclusion of Theorem 3 with $`L=L_1`$ and $`a'`$ the first step in (2).

## 2. Branches on a ray

Assume $`\mathcal Z\ne\varnothing`$. We give the change to the [proof of Anchor Lifts, §§1–4](../anchor-lifts/proof.md), using its notation. Work on the disjoint union of the events $`E_d`$ with their Lebesgue measures, so the point of this space is a pair $`(d,t)`$. At each such point put $`u=dt\bmod1`$ and write $`t=(u+j)/d`$ with $`0\le j<d`$. There are unique integers $`r,s`$ with

```math
I|a u-r|,\ J|b u-s|\le C/A,\qquad br-as\ne0
```

for $`C`$ as in that proof. Thus $`u`$ belongs to the set $`\mathcal B`$ there, of measure $`\lesssim1/(N A^2)`$. Each $`d`$ therefore costs $`\lesssim1/(N A^2)`$. We can assume $`d\asymp_*L`$, retaining total measure $`\gtrsim L/(N A^2)`$.

For each list in $`\mathcal Z`$ we may keep $`\gtrsim N/L`$ hits at its selected center on labels represented by

```math
v=(a x+b y)/e,\qquad |x|\lesssim I,\quad |y|\lesssim J,\quad 1\le e\lesssim1
```

with positive integer $`e`$. Indeed the removal in §§2–4 there can be made to cost an arbitrarily small subpower fraction of the lower bound on the total count. Thus by Markov we can retain the order of the measure with the required counts pointwise for all lists in $`\mathcal Z`$.
Every such hit satisfies

```math
e d n=(r+j a)x+(s+j b)y. \tag{10}
```

At each selected center all contributing pairs $`(x,y)`$ are therefore proportional. Fix one list. Write the pairs as multiples $`k(x_0,y_0)`$ of one primitive pair, signed so that $`v_0=a x_0+b y_0>0`$.

Suppose $`y_0\ne0`$. Write $`R`$ for a dyadic scale of $`\max(J|x_0|,I|y_0|)`$. We have $`R\gtrsim I`$ and $`1\le k\lesssim N/R`$. With

```math
g=(d,r x_0+s y_0+jv_0)
```

the integer $`d/g`$ divides $`k`$ by (10). Each $`(k,e)`$ yields at most one contributing label. The lower count and $`d\asymp_* L`$ thus require

```math
R\lesssim L,\qquad g\gtrsim R. \tag{11}
```

For fixed $`u,(x_0,y_0),d`$ and a possible $`g\mid d`$, the fraction of branches $`j`$ with $`g\mid r x_0+s y_0+jv_0`$ is at most $`(v_0,g)/g`$. This is the correct weight because $`dt=du/d`$ on a single branch. For any nonzero polynomially bounded integer $`w`$ and $`G\ge1`$ we have

```math
\sum_{d\lesssim L}\sum_{\substack{g\mid d\\g\ge G}}
  \frac{(w,g)}g
  \lesssim L\sum_{g\ge G}\frac{(w,g)}{g^2}
  \lesssim L/G. \tag{12}
```

The last inequality follows by summing over divisors $`e`$ of $`|w|`$ and using $`\sum_{g\ge G,\,e\mid g}e/g^2\ll1/G`$.

There are $`O(R^2/N^{1-o(1)})`$ primitive pairs to consider at this scale, since the coordinate bounds are $`O(R/J)`$ and $`O(R/I)`$ with $`R\gtrsim I`$. Apply (12) with $`w=v_0`$ to (11) and integrate over $`\mathcal B`$. The resulting measure is

```math
\lesssim \frac{L}{N A^2}\frac R N.
```

This saves a fixed power since $`R\lesssim L\le N^{1-\epsilon}`$. Sum over dyadic choices and lists to conclude that we may take $`y_0=0`$ for each selected center, retaining the order of the measure.

## 3. The common multiples

We have $`(x_0,y_0)=(\pm1,0)`$ up to the choice of sign. By (12) with $`w=a`$ we can restrict to

```math
g=(d,r+j a)\lesssim1,\qquad f_0=d/g\asymp_*L
```

at negligible cost, taking $`G`$ a sufficiently large subpower. Every contributing $`x`$ is divisible by $`f_0`$.

Fix one denominator $`e_i`$ for each list by pigeonholing over tuples, retaining the orders of both the counts and the measure. The labels selected in each of these lists number $`\gtrsim N`$ overall, by (9) of the cited proof, which bounds the contribution of each label by $`\lesssim1`$ after normalization by $`N A^2`$. Consequently $`I\gtrsim N`$ and $`J\lesssim1`$. For the other lists use their conclusions in Anchor Lifts directly, selecting their denominators separately.

Use the final basis of [Anchor Lifts §4](../anchor-lifts/proof.md#4-the-labels), with $`D`$ the product of the chosen denominators. Its first step is $`a'=a c/D`$ with $`1\le c\le D\lesssim1`$. Each selected label in list $`i\in\mathcal Z`$ has the form $`a' x'`$ with

```math
c x'=(D/e_i)x,\qquad
f:=f_0/(c,f_0)\mid x'.
```

In particular $`f\asymp_*L`$ and this $`f`$ works at once for all lists in $`\mathcal Z`$. The retained union has $`\gtrsim L`$ different indices $`d`$ by the measure bound for each $`d`$. Since $`d/f`$ is an integer $`\lesssim1`$, there are $`\gtrsim L`$ distinct $`f`$. This proves Theorem 3.

## 4. Application to the characterization

Assume (1) of Theorem 1 using the table only for role 1. The raw bound in [All roles §1](common.md#1-keeping-fixed-pieces) still gives $`\sigma_i\asymp_*\sigma`$ for all original roles. Apply the selection of fixed pieces there in role 1 only, obtaining a progression on whose labels the lower bound for role 1 survives deletion over a subset of times of the required measure. Normalize its steps and use the [plane of hits](../cluster-planes/concentration.md#3-a-plane-of-hits) as in [All roles §2](common.md#2-a-single-common-progression). This gives (1)–(2) of Anchor Lifts with $`L=L_1`$, $`A=A_1`$, by assigning each retained time to one of the available multipliers $`d`$. The step bound in (2) of the present paper is satisfied with $`h=h_1`$ up to subpowers, and $`A_1\lesssim h_1`$.

Use Theorem 3 for all lists, including role 1 itself. This gives all the claimed progression and multiplier conclusions. We may enlarge the longer-coordinate bound by a subpower to keep it at least the other bound, shrinking the factor of enlarged injectivity by the same amount. Subpower enlargements of the hit radii cause no difficulty since one can divide the corresponding $`M_i,A_i`$ by the same subpower during the application of Anchor Lifts.

For each original list the resulting progression has $`\gtrsim N`$ labels with second coordinate nonzero. Its maximal step times the corresponding length, taking the maximum over both coordinates, is $`\gtrsim N h_i`$ from any one such label and $`\lesssim N h_i`$ by the [counting argument for the step bounds](../cluster-planes/concentration.md#2-normalizing-a-piece). Hence $`h_i\asymp_*h_1`$ in all original roles. The converse in Theorem 1 uses no table or height restriction beyond polynomial size, as seen in [All roles §3](common.md#3-sufficiency-at-longer-multipliers). This proves Corollary 4.
