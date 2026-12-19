# Divisibility of a structural witness

[Main results and proof index](README.md)

Use [the local notation](../slope-radial/local.md) with $`X=M/N\to\infty`$, $`\|B\|\ll X^{-2-\epsilon}`$. We only need the basic cuts and the numerator bound from §§1–2 there. Those apply by [the relaxed shape estimate](../slope-alias/shape.md). Write $`d\ge2`$, $`D_0=d+1`$, $`b=aB=b_0 b'`$ with $`b'`$ primitive, $`C_v=v/(v,b_0)`$ and $`\beta=(C_v,C_w)`$. Use the original election. We consider ordered pairs of winning hits at distinct centers with both $`qN`$ errors bounded by a fixed $`K`$, in the [bracket limit](../cusp-pairs/witness.md#1-choice-of-blocks) with weight $`q^2`$. In particular $`N`$ goes to infinity before the narrowing primes $`q`$. We use no offsets here.

**Claim.** Fix a compact window in $`\mathbb R^{D_0}`$ and consider a nonzero witness

```math
h=(Bj,qN((bj)t+n))\in\mathcal L=\mathcal L_{t,q}
```

in that window. The notation $`\mathcal L`$ denotes the full lattice before the restriction to the window. For any fixed $`\zeta>0`$, apart from vanishing weighted mass as $`Y\to\infty`$ after the bracket limit, all such witnesses at pairs with $`\beta>Y`$ satisfy

```math
(\beta,b'j)\ge \beta^{1-\zeta}. \tag{1}
```

As usual we extract a common subsequence in $`N`$ before taking these limits, here including the label counts from §4. The assertion permits arbitrary subsequent restrictions of the pairs. It suffices to prove it for primitive witnesses, in a centered ball of fixed radius $`R`$ containing the window, since division by the content preserves the ball and cannot increase the gcd.

## 1. A uniform superlattice bound

Let $`\mathcal L`$ be any lattice with a specified basis of absolute determinant $`q\ge1`$ in dimension $`D_0`$, and denote its last basis vector by $`E`$. Suppose its shortest length is at least $`\eta>0`$, and $`h`$ is a primitive vector of length at most $`R`$. Write $`(j,n)`$ for its coordinates in that basis, with $`j\in\mathbb Z^d`$. Fix $`\alpha>0`$. There is a constant $`T\ge R`$, depending only on $`D_0,R,\alpha,\eta`$, with the following property. Suppose no vector independent of $`h`$ has length at most $`T`$. If $`r`$ is a positive integer such that

```math
r>Tq,\qquad r/(r,j_1,\ldots,j_d)>T,
```

then

```math
\frac1r\#\{x\in\mathcal L+\mathbb Z E/r:|x|\le R\}<\alpha.
\tag{2}
```

Here is a proof. If (2) fails then Poisson summation with a Gaussian yields

```math
\sum_{y\in\Gamma}e^{-\pi |y|^2}\gg_R\alpha q,
  \qquad
\Gamma=\{y\in\mathcal L^*:r\mid \langle y,E\rangle\}.
```

Indeed the superlattice has covolume $`q/r`$ and dual $`\Gamma`$. Write $`\lambda_i,\mu_i`$ for the successive minima of $`\mathcal L,\mathcal L^*`$ in increasing order. We have $`\prod\mu_i\asymp 1/q`$ and $`\mu_i\asymp1/\lambda_{D_0+1-i}`$ by the product bounds and the integral pairing, which gives the lower bounds separately by dimension.
The usual lattice count from a basis comparable to the minima is $`\ll\prod_i(1+Z/\mu_i)\ll_\eta q(1+Z)^{D_0}`$ on a ball of radius $`Z`$ in $`\mathcal L^*`$. Thus for a fixed sufficiently large $`Z=Z(R,\alpha,\eta,D_0)`$,

```math
\#(\Gamma\cap B_Z)\gg_{R,\alpha} q.
```

Choose $`T`$ sufficiently large in terms of these fixed parameters. The indicated points cannot have rank $`D_0`$, since $`\Gamma`$ has covolume $`r/q>Z^{D_0}`$. At rank $`k\le D_0-2`$, the count in their span is at most

```math
O_{Z,\eta}\left(\prod_{i\le k}\mu_i^{-1}\right)
  \ll_{Z,\eta} q\,\mu_{D_0-1}\ll_{Z,\eta} q/T.
```

Here the successive minima in the span are at least the ambient ones. Thus the rank is exactly $`D_0-1`$. Taking independent vectors at those minima in the span gives vectors $`y_i`$ of $`\Gamma`$ with
$`\prod_i |y_i|\ll_{Z,R,\eta,\alpha} 1/q`$, again by the count in that span, since its last minimum is at most $`Z`$.

The vector $`z`$ defined by

```math
\langle y,z\rangle=q\det(y_1,\ldots,y_{D_0-1},y)
```

is nonzero, belongs to $`\mathcal L`$ and has bounded length independent of $`T`$. Evaluate in the dual basis to see that its coordinates are up to sign the integer cofactors of the $`y_i`$ in that basis. In each of the first $`d`$ coordinates this determinant contains a full column or row divisible by $`r`$.
Thus $`z=k h`$ for a nonzero integer $`k`$ of absolute value at most a constant times $`1/\eta`$, and $`r`$ divides every component of $`k j`$. This contradicts the second inequality on $`r`$ for $`T`$ sufficiently large.

## 2. Typical short vectors

Fix a desired error in weighted mass. The [short-line bounds](../cusp-pairs/witness.md#2-construction-and-absolute-continuity) and [narrow count tail](../cusp-pairs/lift.md#2-a-narrow-count-tail) permit us to impose a lower bound $`\eta>0`$ on the shortest length of $`\mathcal L`$, outside this error. For each fixed $`T\ge R`$, whenever $`h`$ occurs we may also require that no vector independent of it has length at most $`T`$. We use the estimates for unrestricted pairs, with a fixed enlarged radius for both errors. In detail the second event discarded requires two primitive lines in a fixed ball, which for capped winner counts has weighted mass $`O_{T,\mathrm{cap}}(1/q)`$ after the $`N`$ limit. The first costs $`O_{\mathrm{cap}}(\eta^{D_0})`$. We may first take the cap large and $`\eta`$ small, then fix $`\alpha`$ and $`T`$ from §1.

Here are two more simultaneous cuts. We can fix a large prime cutoff $`P`$ and a large positive integer $`J`$ so that at every remaining occurrence of $`h`$ and every prime $`p\mid\beta`$,

```math
\begin{cases}
  \nu_p(b'j)<2,\quad j\not\equiv0\bmod p & (p>P),\\
  \nu_p(b'j)<J & (p\le P).
\end{cases} \tag{3}
```

The parameters need only depend on the desired error, the cap and the fixed windows.

Indeed center at the first hit $`m/v`$. The [bounded shear](../slope-palm/anchor.md#1-the-centered-lattice) gives

```math
|Bj|\le R,\qquad
0<\| b_v j\, m/C_v\|_{\mathbb R/\mathbb Z}
  \ll_{R,K}1/(qN),
  \qquad b_v=b/(v,b_0).
```

For strict positivity, apply the local cuts at this anchor. With $`D=(m,C_v)\le L_v^{o(1)}`$ its congruence kernel has no bounded nonzero horizontal vector by [the last assertion on dual coordinates](../slope-radial/local.md#4-dual-coordinates). Also $`j=0`$ is impossible in the fixed ball eventually. For each $`j`$ the probability of the indicated strict inequality for uniform $`m`$ is at most $`O_{R,K}(1/(qN))`$, by equal spacing on the finite subgroup. For every integer $`l\ll X^2`$ the number of candidate $`j`$ with $`l\mid b'j`$ is $`O_R(N/l)`$ and the number with $`l\mid j`$ coordinatewise is $`O_R(N/l^d)`$. This follows by counting each class modulo $`l`$, since $`lB=o(1)`$ and $`b'`$ is primitive. The set of $`j`$ can be chosen independently of $`m`$. At distinct centers $`\beta\le(v,w)\ll_K X`$ by the nonzero displacement, so $`l=p^2`$ is allowed for the large primes.
Use $`l=p^J`$ for the finitely many others when $`N`$ is large. The contribution to the weighted mass after imposing the cap $`B_1`$ on the number of winning hits is at most

```math
O_{R,K}\left(B_1\left(
  \sum_{p>P}(p^{-2}+p^{-d})+\sum_{p\le P}p^{-J}
\right)\right).
```

Here each first label has raw hit probability $`2K/(qN)`$, we sum over at most $`N`$ of them, and each winning hit has at most $`B_1`$ possible winning partners. This proves (3).

## 3. Selecting a prime power

Fix a label pair and a prime power $`p^a\parallel\beta`$, $`a\ge1`$. Write $`s=p^{a+\nu_p(b_0)}`$. Both speeds are divisible by $`s`$. Consider the full orbit of shifts $`t\mapsto t+i/s`$ for $`i\bmod s`$, using period one for the pair and the linear lattice. The two raw errors and distinctness of centers are unchanged. On any orbit where both hits win somewhere, both win on at least a quarter of its shifts. To see this, the numerator valuations away from $`p`$ are fixed, and each winner imposes an upper bound on the $`p`$-valuation or no condition, by monotonicity of exclusion at the center. Each proper nonempty exclusion is one congruence class of depth at least one. Two such classes have union of relative size at most $`3/4`$ unless they exhaust the orbit, since the two $`1/2`$ classes at $`p=2`$ are equal or disjoint.

Now fix $`\ell=\nu_p(b'j)`$ with $`0\le\ell<a`$ subject to (3), and put $`r=p^{a-\ell}`$. On an orbit take a starting $`t`$ satisfying the good conditions of §2 with a primitive witness having this value of $`\ell`$.
At any other shift a witness of the same valuation in the fixed ball is, at this starting time, a point in

```math
\mathcal L+\mathbb Z E/r,\qquad E=(0,qN).
```

For fixed such point its horizontal coordinate determines its own $`j'`$, and the congruence for its vertical coordinate determines at most one class of shifts $`i`$ modulo $`r`$, because $`b j'/s`$ has reduced denominator $`r`$. Thus the fraction of all shifts admitting a witness with this valuation is bounded by the left side of (2). By (3), $`(r,j_1,\ldots,j_d)\le P^J`$ at the starting witness, so that for $`r>TqP^J`$ this fraction is at most $`\alpha`$. Comparing to the fraction with both winners, the relative cost of good occurrences of the indicated witness among all winning pairs on that orbit is at most $`4\alpha`$. This comparison uses only one good starting point if it exists. No good conditions are required of the other shifts.

It follows by summing over at most $`J+2`$ possible valuations that for this fixed prime the fraction of good occurrences with

```math
p^{(a-\nu_p(b'j))_+}>TqP^J \tag{4}
```

among all winning pairs with these labels is at most $`4(J+2)\alpha`$. This holds in the integrated measure by shift invariance.

For $`\beta>1`$ choose a prime divisor with probabilities $`a\log p/\log\beta`$ for $`p^a\parallel\beta`$. If a primitive witness fails (1), the expectation of $`(a-\nu_p(b'j))_+/a`$ under that choice exceeds $`\zeta`$. At each fixed $`q`$ the total weight of primes for which the numerator is positive but (4) fails tends uniformly to zero as $`\beta\to\infty`$. Indeed each of those primes is at most $`TqP^J`$ and each exponent $`a`$ is bounded at fixed $`q`$ by (3) and failure of (4). For $`\beta>Y_q`$ sufficiently large the probability of (4) is therefore at least $`\zeta/2`$. Integrating over this choice bounds the mass with $`\beta>Y_q`$ failing (1) after the cuts by $`8(J+2)\alpha/\zeta`$ times the full mass of winning pairs. This uses only one probability distribution per label pair, even if more than one prime is eligible at a given occurrence.

## 4. The fixed cutoff

Although $`Y_q`$ above may depend on $`q`$, the weighted contribution of $`Y<\beta\le Y_q`$ is at most

```math
O_K\left(N^{-2}\#\{(v,w):Y<\beta\le Y_q\}\right)
```

by the [elementary distinct-center bound](../short-relations/moments.md#1-two-nearby-times). Pass to a subsequence on which the normalized counts at each integer $`\beta`$ converge. Their limiting sum is at most one. Taking $`N`$ to infinity first thus bounds the last display uniformly in $`q`$ by a constant times the tail of this summable series. The same estimate bounds the total weighted pair mass by a constant.

In particular we may first fix the count cap, $`\eta,P,J`$ for the desired error. Then choose $`\alpha`$ sufficiently small and $`T`$ accordingly. The small-line and multiple-line costs of §2 apply with these parameters, and the last finite tail disappears as $`Y\to\infty`$. This proves (1) on the extracted limits, as needed.

## 5. One divisor per pair

We need a consequence of §3 in its own right. For each $`\beta>1`$ write $`P_\beta=p^a`$ for its largest exact prime power divisor and define

```math
D_\beta=p^{\lceil a/2\rceil}.
```

Apart from the same arbitrarily small cost for $`\beta>Y`$, every witness in the fixed ball satisfies

```math
D_\beta\mid b'j. \tag{5}
```

Indeed $`P_\beta\to\infty`$ with $`\beta`$ since there are only finitely many products with a bounded maximum prime power. Thus if (5) fails, $`p^{a-\ell}\ge\sqrt{P_\beta}`$ tends to infinity. Apply §3 at this single prime, then §4, with no randomized choice required.

For any fixed $`A>0`$ one has

```math
\sum_{\beta>1}\frac{\tau(\beta)^A}
{\beta D_\beta}<\infty. \tag{6}
```

In the range $`2^r\le P_\beta<2^{r+1}`$ use $`D_\beta\ge2^{r/2}`$. The remaining sum over $`\beta`$ in this range is bounded by

```math
\prod_{p<2^{r+1}}\left(1+\sum_{j\ge1}
  \frac{(j+1)^A}{p^j}\right)
  \ll_A (1+r)^{O_A(1)}
```

by the elementary Mertens bound. This proves (6). In the application we take the divisor $`D_\beta`$ only above a large fixed cutoff and take the divisor one below it. This preserves summability with a constant depending on that cutoff.

## 6. Localizing before orienting the pair

We can restrict the label pairs further by

```math
\beta\le \min(L_v,L_w)^{o(1)} \tag{7}
```

before choosing which hit will be the anchor. More precisely, there are exponents $`\eta_N\downarrow0`$ making (7) valid outside vanishing weighted mass **on the occurrence of the witness**.

Indeed, at any fixed winning count cap, the estimate of §2 for $`p^a\mid b'j`$ at the first label costs $`O(1/p^a)`$ in the normalized mass after summing the labels, also for any choice $`p^a\ll_K X`$ depending on $`v`$. At each label use this bound for the prime powers of $`C_v`$ through that range. Primes above $`L_v^{10(d+3)}`$ may first be discarded with vanishing cost by [local (4)](../slope-radial/local.md#2-divisors-near-this-length). On the remaining primes the normalized first moment of
$`\log(\beta,b'j)/\log L_v`$, counting with the cap and the chosen witness, is bounded by a fixed multiple of

```math
\sup_v\frac{1}{\log L_v}
\sum_{\substack{p\mid C_v\\p\le L_v^{10(d+3)}}}
  \frac{\log p}{p-1}=o(1)
```

by the calculation for local (5). Here $`\beta\le(v,w)\ll_K X`$ accounts for the prime-power cutoff.
Choose $`\eta_N\downarrow0`$ so slowly that this supremum is $`o(\eta_N)`$ and $`\min_v L_v^{\eta_N}\to\infty`$. The bound is uniform at each fixed cap, and we can use the same exponents at either position. By Markov and (1) with $`\zeta=1/2`$, the pairs violating (7) in the stated interpretation have vanishing mass on the occurrence, removing the cap by the narrow count tail. We will use (7) as a deterministic condition on labels and (5) as a single sublattice restriction, both at the original witness before any signed comparisons.
