# The long axis of an almost cover in a planar progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose almost all times are covered at the Lonely Runner radius by speeds chosen from one two-generator progression of volume $`N^{1+o(1)}`$. Unless its reduced range is itself $`N^{1+o(1)}`$, the long axis must supply a positive fraction of the speeds, in the precise sense below. This follows by using the [planar mixed moments](../planar-moments/mixed.md) and the [planar conditional law](../pair-sparse/planar.md) together in the [return-pair argument](../return-pairs/README.md#3-the-covering-argument).

## 1. Result

Let $`V`$ consist of at most $`N`$ distinct positive integers, and let

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)
```

for uniform time modulo one. Take integers $`A,B`$ with $`\gcd(A,B)=1`$, and integral half-lengths $`1\le I\le J`$. Put

```math
P=\{Ax+By:x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},
  \qquad H=\max(|A|I,|B|J)/N.
```

**Theorem.** For every $`\epsilon>0`$ there exist $`c>0`$ and $`N_0`$, depending only on $`\epsilon`$, such that

```math
N\ge N_0,\qquad V\subset P,\qquad IJ\le N^{1+c},
  \qquad H\ge N^\epsilon,\qquad p_N(V)<c
```

imply

```math
\#\{v\in V:v=|B|j,\ 1\le j\le J\}\ge cN. \tag{1}
```

There is no upper bound on the sizes of the generators. If $`A,B`$ have a common positive divisor, divide both of them and all speeds by their gcd to define $`H`$, then restore the factor in (1). This is valid by invariance of uniform measure under integer multiplication.

For example, let $`V=V_N`$ have $`p_N(V)\to0`$ and $`IJ\le N^{1+o(1)}`$. The following consequences allow arbitrary common factors of the generators.

* If $`J=o(N)`$ then **all** the labels are in one grid $`g[1,N^{1+o(1)}]`$, taking $`g=\gcd(A,B)`$. Indeed (1) would contradict the axis size on any subsequence with reduced $`H\ge N^\epsilon`$, so after division the largest label is at most $`2NH\le N^{1+o(1)}`$.
* In general, for every fixed $`\delta>0`$, some grid $`g[1,N^{1+\delta}]`$ contains a positive fraction of the labels, with a lower bound on the fraction depending on $`\delta`$. Use $`\epsilon=\delta/2`$ in the theorem. If reduced $`H<N^\epsilon`$, take $`g=\gcd(A,B)`$. Otherwise use (1) with $`g=|B|`$. In particular there is a grid of length $`N^{1+o(1)}`$ containing $`N^{1-o(1)}`$ labels by diagonal choice.

Here $`g[1,L]`$ denotes the positive multiples of $`g`$ with quotient at most $`L`$. The conclusions concern lists contained in the indicated box. A small uncovered probability suffices throughout.

## 2. Passage to the planar laws

Suppose the theorem fails for a fixed $`\epsilon`$. Taking $`c\downarrow0`$ gives a sequence with $`N\to\infty`$, $`H\ge N^\epsilon`$, $`p_N(V)\to0`$, $`IJ\le N^{1+o(1)}`$ and only $`o(N)`$ labels on the indicated axis. Delete those labels, losing at most $`o(1)`$ in coverage by the union bound. Each remaining label uses a **shifted row**, meaning $`x\ne0`$. The union bound also gives $`|V|\ge(1-o(1))N/2`$ for the remaining list. Hence $`IJ=NK`$ with $`K`$ and $`1/K`$ subpower.

We check how to apply the return-pair proof when its general pair threshold is unavailable. The [exclusion for very large generators](../planar-moments/consequences.md#1-the-limits-of-the-two-winning-masses) rules out $`H>N^{10}`$ along any subsequence. Equivalently, apply [short relation generation](../rigidity/README.md#1-results) to an almost covering sublist. The scaled kernel minimum $`H/K`$ makes every generating relation of length at most $`N^2`$ hold on the rows when $`H>N^{10}`$. The rows of this sublist must then be proportional. The nonzero first coordinates allow at most $`2I=o(N)`$ labels on one line through zero, a contradiction. Thus the speeds have polynomial size. The [pair cuts in the plane](../planar-moments/torus.md#4-using-the-upper-bound) imply

```math
\frac{\max(v,w)}{\gcd(v,w)}\ge NH Q^{-18}
  \quad\text{outside }o(N^2)\text{ ordered pairs},\qquad
Q=\max(K,\log N). \tag{2}
```

In particular the ratio is at least $`N^{1+\epsilon/2}`$ outside those exceptions, and no grid of length $`O(N)`$ holds a positive fraction.

Keep a [minimal almost covering prefix](../coupled-mass/shift.md#1-choosing-a-prefix) in increasing speed order, passing to subsequences as needed and retaining $`N`$. Split this prefix into the sparse part $`W`$ of additive energy $`o(N^3)`$ and the [structural parts grouped in classes](../rank-cutoff/README.md#2-reduction-and-progression-classes), with union $`S`$. Finite collections of fixed positive-density parts exhaust the structural proportion. Each such part lies in a progression of bounded rank and volume $`O(N)`$, with constants allowed to depend on the part. For each fixed collection, merge the parts of each class. Every fixed enlarged observation window has bounded rows after fixed simultaneous scaling, by the [planar lifting lemma](../planar-moments/embedding.md#3-merging-and-transformations). The scaling is internal to the proof of the limiting identities. It can be taken common to the tested lists and windows. Fixed enlargements still have polynomially bounded labels. By (2), in horizontal dimension one we can drop the zero layer, whose selection would be on a grid of length $`O(N)`$.

Elect the least speed at each rational center separately in $`W`$ and in each structural class. Work with the joint limiting laws of the sparse winning count $`X`$ and the total structural winning count $`T`$, including displacements and fixed finite approximations with fresh elections. Use common time modulo $`N!`$ for all fixed principal levels. Write $`m=\mathbb E X`$, $`t=\mathbb E T`$ and pass to a limit $`w=\lim 2|W|/N`$. Then

```math
\begin{gathered}
X+T\ge1\text{ almost surely},\qquad
1\le m\le w\le2-t,\qquad t\ge5/9,\\
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le(2-t)^3-6(m-1)(2-m-t).
\end{gathered} \tag{3}
```

Here $`(u)_k`$ is a falling factorial. Indeed the elections preserve coverage. The [two planar mass bounds](../planar-moments/consequences.md#1-the-limits-of-the-two-winning-masses) apply to the prefix, with the election in all of $`S`$ giving a lower bound for the sum over the classes. The sparse cubic estimate is [the planar restoration calculation](../planar-moments/consequences.md#3-restoring-the-discarded-sparse-hits). For the last inequality the derivative of $`u^3-6(m-1)(u-m)`$ is at least $`3m^2-6(m-1)>0`$ on $`u\ge m`$.

## 3. Conditional and shifted inputs

At a finite merger let $`\mathcal Z`$ be the [enlarged observation](../line-probabilities/finite.md#1-columns-and-occupied-lines) with ordinary lattice data, principal levels and the coefficient observations used there. For any uniformly bounded label intervals of scaled errors $`N(vt-n)`$ the following three inputs are available.

1. The sparse winning counts have their nominal conditional means given $`\mathcal Z`$. Ordered counts on two distinct sparse winners have the product conditional means, with the two interval families allowed to differ. These are the [preliminary planar conditional identities](../pair-sparse/planar.md#2-conditional-moments-before-imposing-the-joint-mark), including the coefficient observations. All required dilates have bounded rows in fixed enlargements, still shifted, and their fixed finite unions are sparse by the Fourier triangle inequality.
2. Given the additional horizontal marks at any two eligible structural columns the conditional sparse first moment is unchanged, by the [planar joint mark theorem](../pair-sparse/planar.md#1-statement). This includes the bits on each of two distinct possible lines, using finitely many multiples first. In one factor the two lines have independent columns, and in horizontal dimension one the zero layer does not contribute. Levels already test the integrality of the index and numerator at fixed rational multiples.
3. For two distinct sparse winners and one arbitrary structural selection, the mixed third moment in the limiting law equals the product of the three means by the [planar mixed theorem](../planar-moments/mixed.md#1-hypotheses). This holds for raw counts in one layer and for counts with the structural election in a fixed class, adding over classes. The structural selections used with an election are all shifted. For one sparse and two structural positions one can first treat the two distinct structural lines by their marked pair intensity and then use item 2.

In 1 and 2 each fixed collection of coefficient observations uses the simultaneous systems of the finite line proof. Take increasing systems and conditional expectations as there to pass to the countable observations. In particular 1 invokes the **unmarked** sparse pair identity with coefficient observations. A conditional sparse pair identity with an additional arbitrary line mark is unnecessary.

These inputs give the [line probability law](../line-probabilities/README.md#2-the-law). Indeed at the finite merger the independence of any three line indicators given $`\mathcal Z`$ is a statement about the structural observations only. Items 1 and 2 give the needed sparse conditional moments. The first weighted identity uses the structural pair formula. For the second weighted identity in [the finite calculation](../line-probabilities/finite.md#3-the-two-weighted-formulas), a condition $`b\mid n`$ at a structural column is tested by dividing time by $`b`$ and multiplying the sparse list by $`b`$. The new list is still sparse with shifted rows in a fixed enlargement and the same sparse election under the change of time. Item 3 applies to it and the unchanged structural selection in each term of the approximation. The domination there uses item 3 on a bounding raw count. This proves both weighted identities. The [exhaustion and sorting argument](../line-probabilities/limit.md) now uses the finite laws, the merger and window bounds of §2 and the integrable limiting sparse square from item 1. Hence it yields the required sorted probabilities and moments in the limiting law.

For the displacement chosen by [the return-pair rule](../return-pairs/global.md#1-choosing-one-displacement) the limiting total departure mean is at most $`1/5`$. The [speed tightness proof](../coupled-mass/shift.md#2-two-shifts) applies by (2) and minimality of the prefix. A winner in the full list wins in its own class. Thus for terminal displacement $`\tau`$ the scaled velocities $`N\tau v`$ are tight under mass $`1/N`$ per label. Work first with a fixed velocity cutoff in $`W`$ and a fixed structural merger.

* On any positive-density layer the velocities are bounded affine functions of horizontal position with bounded coefficients. Otherwise their normalization by the largest coefficient would give a limiting nonzero affine form vanishing on positive mass, by tightness, impossible by the shrinking mesh. Thus shifted structural tests in fixed windows still use the observations and the bits on their own line. On each line the choice of sign precluding an arrival is measurable in $`\mathcal Z`$, since errors and displacements scale by the same factor on multiples.
* At the two endpoints and at any fixed finite mesh of intermediate times the sparse tests are disjoint error intervals or fixed finite unions of them. Items 1–3 apply. Distinct winners within a structural class use different lines on the charts. The two structural entries use the [marked pair formula](../line-probabilities/finite.md#3-the-two-weighted-formulas), also for the bounded shifted interval tests. Winner exclusions use the same finite multiples on an enlarged bounded error window, since the slower competing speed at the same center has smaller absolute error.
* Consequently the [six-count law and shifted observation identities](../return-pairs/barrier.md#1-variables) hold. In particular all factorial moments through order two and all mixed third moments are the products of the appropriate means. The conditional formulas for the sparse first moments with two lines and for the sparse pair moments with $`\mathcal Z`$ hold at the meshes as well. The same argument gives both mixed products for [arrivals and departures at three times](../return-pairs/end.md#2-the-two-products).

For the passages to the full lists use the exhaustion in [the six-count proof](../return-pairs/barrier.md#1-variables) and [the shifted proof](../return-pairs/barrier.md#3-opposite-shifts-and-a-local-estimate). Fixed finite sets of times suffice before taking limits in mesh size. The probability of any change caused by omitted labels tends to zero by tightness and the raw means. In a common limiting law endpoint domination and Fatou applied to finite-stage square and mixed cubic bounds give integrable majorants for the mixed moments. Thus these passages require no convergence of untruncated finite third moments. The clipping and exhaustion for [last departures](../return-pairs/last.md#4-exhaustion) and [transient arrivals](../return-pairs/end.md#4-exhaustion-and-constants) use just these inputs.

Finally the [angular and independent costs](../return-pairs/price.md#3-limiting-angular-and-independent-costs) apply by the structural projection theorem there, which permits the zero layer in dimension two and the nonzero layers in dimension one. We have now obtained (3), the line law and every shifted input of the [price inequalities](../return-pairs/price.md), including the [partition estimate](../return-pairs/mesh.md). The [checked strict inequality](../return-pairs/README.md#4-exact-checks) contradicts (3). This proves (1).

## 4. A uniform bound at one external speed

Here is a separate finite estimate for the pair-height obstruction. It also applies when only part of the speed list is in the progression. Put $`M=NH=\max(|A|I,|B|J)`$. Call $`w`$ shifted when $`w=Ax+By>0`$ in the box with $`x\ne0`$. Count each integer $`w`$ only once.

For **any** positive integer $`v`$, including one outside the box, and any $`T,G\ge1`$, the number of shifted labels with

```math
\max(v,w)/\gcd(v,w)\le T
```

is bounded by

```math
\begin{cases}
  2I,&M>2IJT^2,\\
  2I+12IJ\,TG/M+\tau(v)(2I+4IJ/G),&M\le2IJT^2.
\end{cases} \tag{4}
```

In the second case one may assume $`v\le4IJT^3`$, since otherwise the count vanishes. Here $`\tau`$ counts positive divisors.

Indeed, any two qualifying labels $`w,w'`$ have reduced ratio of height at most $`T^2`$ by composing through $`v`$. If their representing rows are independent, the nonzero vector

```math
\frac{w'(x,y)-w(x',y')}{\gcd(w,w')}
```

is an integral multiple of $`(B,-A)`$. Dividing the coordinates by $`I,J`$, its maximum norm lies between $`M/(IJ)`$ and $`2T^2`$. This proves that all qualifying rows in the first case are proportional. Since $`x\ne0`$ there are at most $`2I`$ possibilities. In the other case use $`v\le T w\le 2TM`$ if the count is nonzero.

For $`R>0`$ the number of shifted labels at most $`R`$ is bounded by $`2I+12IJR/M`$. If $`M=|B|J`$ count at most $`1+2R/|B|`$ choices of $`y`$ per $`x`$. Otherwise $`M=|A|I`$. For $`|B|J<R`$ there are at most $`4IR/M`$ nonzero $`x`$ by $`|Ax|\le R+|B|J`$, and at most $`3J`$ choices of $`y`$. For $`|B|J\ge R`$ there are at most $`\min(2I,4I|B|J/M)`$ choices of $`x`$, each with at most $`1+2R/|B|`$ choices of $`y`$. These bounds give the claim.

It remains to count $`w>TG`$. Each is divisible by some $`d\mid v`$ with $`d>G`$. Write $`h=\gcd(d,B)`$. Divisibility forces $`h\mid x`$ and then restricts $`y`$ to one class modulo $`d/h`$. There are at most

```math
(2I/h)(1+2Jh/d)\le 2I+4IJ/G
```

choices for this divisor, proving (4).

In particular for fixed $`0<\epsilon\le1`$, $`IJ\le N^{1+o(1)}`$, $`H\ge N^\epsilon`$, every external label has at most $`N^{1-\epsilon/4+o(1)}`$ shifted partners of pair height at most $`N^{1+\epsilon/2}`$. Take $`G=N^{\epsilon/4}`$ and use the divisor bound for polynomial-size integers in the second case and $`I\le\sqrt{IJ}`$ throughout.

## 5. Finite checks

Run with Python 3.10 or newer and assertions enabled.

```sh
python3 -IB check_axis.py
```

The [script](check_axis.py) tests the individual height and divisor counts, the proportionality criterion and (4), including external speeds and both orders of magnitude of the generators. The main limiting result also uses the [separate return-pair checks](../return-pairs/README.md#4-exact-checks).
