# A displacement that counts the entire upper interval

This is the geometric part of the [bounded-height argument](README.md). The row count and the inequalities for limits in this note have no restriction on the dependence on residues. The additional hypothesis enters in the [application of the finite tables](application.md).

## 1. An unconditional count

Put $`N=n+1`$, $`C=7/3=2+c`$ and $`c=1/3`$. Let $`V_N\subset[1,CN]\cap\mathbb Z`$ with $`|V_N|\le N`$. Suppose

```math
p_N=|\{t\in\mathbb R/\mathbb Z:\min_{v\in V_N}\|vt\|>1/N\}|\longrightarrow0.
```

One may discard $`o(N)`$ arbitrary additional speeds by the union bound. Write $`U_6`$ for numbers prime to six.

**Theorem A.** Put $`\rho_q=\varphi(q)/q`$ and $`V(q)=\{v\in V_N:(v,q)=1\}`$. For every fixed $`a>0`$, apart from $`o(N)`$ missing $`q\in U_6`$ with $`q/N=2+d`$, $`a\le d\le c`$,

```math
\begin{aligned}
  \frac{|V(q)|}N\ \ge\ &(1-d/3)\rho_q
    +\frac1N\#\{v\in V(q)\cap U_6:v>2N\}
  \\ &+\frac1N\#\{v\in V(q): (2-d)N<v<2N,\ 0<\nu_2(q-v)\in 2\mathbb Z\}
    -o(1).
\end{aligned}\tag{1}
```

In particular the second term counts the entire upper interval even when $`2+2d<C`$.

For the second part we will also use the positive Fourier compactification of [the branching argument, Appendix A](branching.md). Its relevant properties are stated in Section 4.

## 2. Three directions besides the denominator

We write real positions divided by $`N`$ and carry integer labels without this scaling. In this section $`Q=q/N=2+d`$, $`x=h/N`$, $`0<x<Q/2`$ and $`(q,h)=1`$. Suppose $`q`$ is missing and $`q\in U_6`$. Divide the representatives into $`I=(0,d)`$, $`B=(d,1)`$ and $`T=(1,Q/2)`$. Endpoints can be omitted. A candidate is present when the indicated positive integer is in the list, with candidates above $`CN`$ always absent.

Use two ordinary candidates $`h,q-h`$ in each row in $`B\cup T`$. Make the following additions.

* In $`B`$ add $`3h`$ if $`1-d<x<C/3`$. Add $`2(q-h)`$ if $`2(Q-x)\le C`$. These possibilities are disjoint since the former requires $`d>2/9`$ and the latter $`d<1/6`$.
* In $`T`$ add $`q-2h`$ and one predetermined member of $`2h,2(q-h)`$ not divisible by three. At least one is available for the choice since $`3\nmid q`$. A chosen candidate above the height simply counts as absent.

The tests we need, outside $`o(N^2)`$ pairs on the specified scale, are

1. Each $`T`$ row has a present candidate.
2. An empty $`B`$ row forces **both** $`2h`$ and $`q-2h`$ to be present.

The second conclusion uses the low pair test that $`u`$ or $`2u`$ is present for all but $`o(N)`$ integers $`0<u<cN`$. To recall its proof, when both are missing take $`t=(p+s/N)/u`$ with $`p`$ a unit modulo $`u`$ and $`s`$ just above $`1/3`$. Multiples of $`u`$ miss. At $`y=u/N<c`$ the only possible nonzero grid residue is $`-1`$, coming from speeds of normalized size at least $`(1-y)/s`$. The remaining terminal interval up to $`C`$ has length less than $`y`$ with fixed slack on compact subintervals of $`(0,c)`$, since $`C-3(1-y)<y`$. Inclusion-exclusion gives a positive share of unused unit classes there. The fraction-spacing argument below gives the claim. More explicitly, on a fixed compact subinterval choose $`s>1/3`$ sufficiently close to $`1/3`$, then $`0<\gamma<3s-1`$ sufficiently small. Even with the lower endpoint decreased to $`(1-(1+\gamma)y)/s`$ to test clearance $`(1+\gamma)/N`$, the interval of possible speeds has length at most $`(1-\kappa)u`$ in integer units for some $`\kappa>0`$ on each such compact subinterval. Inversion permutes the unit classes, and the interval contains at most $`(1-\kappa)\varphi(u)+O(2^{\omega(u)})`$ integers coprime to $`u`$.

We will also use the same two-term conclusion for $`C/3<y<1`$. Here $`3u`$ exceeds the height, so if $`u,2u`$ are absent every reduced fraction $`p/u`$ has clearance at least $`1/u`$. This again leaves only $`o(N)`$ exceptions by trimming and spacing.

**The new displacement.** Suppose $`d<x<c-d`$, precisely the range in $`B`$ where $`q+h`$ could be an additional representative. Choose $`p h\equiv1\pmod q`$ and take

```math
t=(p+s/N)/q,\qquad s=\frac{Q-1}{Q+x}+0^+.
```

Here $`0^+`$ means a sufficiently small positive increment. At zero increment $`e=(1+sx)/Q=(1+x)/(Q+x)>1/2`$ and $`s+e=1`$. After the increment $`e>1/2`$, $`s<1/2`$, $`s+e>1`$. A candidate $`v`$ of normalized size $`w`$ requires

```math
v\equiv jh\pmod q,\qquad |j+sw|\le Q.
```

Consequently $`-3\le j\le2`$. For $`j=2`$ the speed is at least $`2h`$ and $`2e>1`$ excludes it. For $`j=1`$ the extra $`q+h`$ is excluded by $`s+e>1`$. For $`j=-3`$ the only possible speed is $`q-3h`$, since $`2Q-3x>C`$. It is excluded by $`s-3e<-1`$. The only remaining possibilities are

```math
h,\quad q-h,\quad q-2h,\quad q.
```

Hence an empty row forces $`q-2h`$, and the low pair test supplies $`2h`$.

**The other rows.** If $`x>c-d`$ then $`q+h`$ is above the height. At $`p/q`$ with $`p h\equiv1\bmod q`$, an empty row can only be blocked by the doubled orientations

```math
2h,\ q+2h\qquad\text{and}\qquad q-2h,\ 2(q-h).
```

Here $`q+2h`$ is out of range. In $`B`$ the last candidate is already in the enlarged row if within range, so a failure of test 2 leaves at most one possible hit. In $`T`$ the two extra terms remove $`q-2h`$ and one of the two even possibilities, also leaving at most one.

If there is a single hit $`v`$, orient $`p`$ so that $`pv\equiv 2\bmod q`$, and move to $`t=(p+(d/V)/N)/q`$ where $`V=v/N`$. This brings the hit to the boundary. We have $`V>d`$, and $`V>2d`$ if $`v`$ is even. A new hit at a speed $`w`$ of normalized size $`W`$ gives

```math
2W+jV=\ell Q,\qquad j\ge3,\quad \ell\ge1,\qquad j-Wd/V\le Q.
```

Indeed the five central residues are no longer possible for any other speed. Substitution gives

```math
V\le\ell d/(j-2),\qquad W\ge\ell(1-d/(j-2)).
```

The cap $`C=7/3`$ implies $`\ell\le3`$, and $`\ell=3`$ forces $`j=3`$. The case $`\ell=1`$ is excluded by $`V>d`$, and $`\ell=2`$ would need $`j=3`$ and $`v`$ even, contrary to $`V>2d`$. Thus $`\ell=j=3`$ and $`v`$ is odd by the integer equation. The only possibility is $`v=q-2h`$ in $`B`$ and $`w=3h`$ with $`x\ge1-d`$, already accounted for up to an endpoint. Without such a hit move slightly farther to obtain strict clearance.

For precision about errors, first trim all boundaries in $`(d,x)`$ by a fixed small amount, including $`d=0`$ and the equality lines in the preceding exclusions. The list of possible $`j,\ell`$ is bounded since $`d/V<1`$. The displayed strict margins then allow a uniform positive increment and clearance $`(1+\gamma)/N`$ for some fixed $`\gamma>0`$ when a test fails. Equivalently, a failure of uniformity on a compact subset gives a limiting hit with the weak inequalities above. The same applies to the low pair test on compact subintervals. Each successful pair gives a time within $`O(N^{-2})`$ of a reduced fraction of denominator at most $`3N`$, with bounded constants after trimming. The fractions are distinct up to bounded multiplicity since inversion recovers $`h`$ up to sign. Their spacing is at least $`1/(9N^2)`$. Intervals of radius $`\gamma/(6N^2)`$ give strict clearance and have bounded overlap. Hence only $`o(N^2)`$ pairs fail the tests, after letting the trimming go to zero. For the low pair test one uses $`\sum_{u\le N}u/\varphi(u)=O(N)`$, by expanding over squarefree divisors, to see that a positive proportion of denominators supplies $`\gg N^2`$ unit labels. The same arguments apply immediately above $`d=c`$, at a cost $`O(\epsilon N)`$ rows per denominator for $`c<d<c+\epsilon`$ where the low-pair range has ended or the extra $`3h`$ is below $`2N`$. All strict exclusions for $`\ell\ge4`$ and for $`\ell=3,j\ge4`$ persist for sufficiently small $`\epsilon`$.

## 3. Counting the rows

Fold $`2h`$ into $`f(h)=\min(2h,q-2h)`$. This permutes the signed representatives and preserves the unit condition. Its inverse at $`j`$ is $`j/2`$ for even $`j`$ and $`(q-j)/2`$ for odd $`j`$. Its image of $`B`$ lies in $`B\cup T`$, and its image of $`T`$ is the odd part of $`I`$. A vacant $`B`$ row reserves one excess ordinary candidate at its successor. This leaves at least one candidate per row on average. A row at $`d<j/N<2d`$, $`j`$ even, cannot lose its excess to a reservation.

The ordinary candidates cover the positions in $`(d,2)`$ once each, and the extra $`q-2h`$ terms cover the odd part of $`I`$. Extra even candidates from $`T`$ are in $`(2,2+2d)`$ and avoid multiples of three. The extra $`2(q-h)`$ from $`B`$ lie above $`2+2d`$. The $`3h`$ terms are above 2, are multiples of three and are used only for $`d>2/9`$, when no extra $`B`$ doubles are used. All maps are injective on their indicated domains, and they preserve coprimality to $`q`$. Thus the groups are disjoint and leave **every** $`U_6`$ position above 2 uncounted.

There are $`(1-d/2)N\rho_q+o(N)`$ unit rows in $`B\cup T`$. Among unit even indices of $`I`$, pair every index of positive even two-adic valuation with its half. There are $`(d/6)N\rho_q+o(N)`$ such pairs, each contributing a candidate except for $`o(N)`$ failures by the low pair test. The remaining even indices are those of odd valuation between $`dN/2`$ and $`dN`$. For each such $`u`$, the unreserved excess at $`j=2u`$ plus the contribution of $`u`$ is at least the indicator of $`q-j`$ being present, by the same test. Summing gives (1). All progression counts here have errors $`O(2^{\omega(q)}\log(2N))=o(N)`$ by inclusion-exclusion. The $`o(N^2)`$ exceptional pairs in Section 2 cost $`o(N)`$ per denominator outside $`o(N)`$ choices by a slow diagonal choice. This proves Theorem A.

## 4. The limiting tests with fractional densities

Use the positive-list Fourier compactification cited in Section 1. It suffices to know the following properties. Write $`\mathcal L=\mathbb R\times\widehat{\mathbb Z}\times K`$ and $`L_N(v)=(v/N,\Phi_N(v))`$, with the profinite coordinate of $`\Phi_N(v)`$ equal to $`v`$. Unweighted counts divided by $`N`$ converge locally to product Lebesgue and Haar measure. Counts with the indicator $`A_N`$ of $`V_N`$ converge to this measure times $`0\le F\le1`$. Continuous compactly supported approximations $`B`$ to $`F`$ in $`L^1`$ give

```math
\limsup_N N^{-1}\|\widehat{A_N-B\circ L_N}\|_\infty\le \|F-B\|_1.
```

This is (A1) of the cited appendix. We use the same assertion for the complement on a bounded interval by continuous approximation of its endpoints.

For the finitely many marks $`A_N(L(q,h))`$ used here, where $`L`$ is an integral linear form, take a joint subsequential weak limit over $`L_N(q),L_N(h)`$ on bounded real rectangles. Disintegrate over the two labels. Any three pairwise nonproportional forms have conditionally independent marks with means $`F(L)`$. For clarity, an integral pair of nonproportional forms parametrizes a sublattice of finite index, the congruences for which are recorded by the profinite coordinates. The counting limit there is given by product measures restricted to those congruences, with the corresponding index normalization. For three forms, replace one factor by a continuous approximation. The error after division by $`N^2`$ is bounded by a constant times the normalized Fourier error. Indeed in the three form coordinates there is one nontrivial integral relation with three nonzero coefficients and at most a fixed finite-index restriction, handled by finitely many characters. Apply Fourier inversion in the relation and Cauchy–Schwarz to the other two transforms, using Parseval. Continuous tests on the pair of labels are handled first by finite sums of separated characters and real exponentials on a bounded box, then by uniform approximation. They merely shift frequencies and the compact real cutoffs can be imposed on individual form coordinates. Replacing all three factors and taking the approximation error to zero proves the assertion. The same proof permits an arbitrary bounded mark at one of the three positions, using its own subsequential weak density. After the other two replacements only weak convergence is needed. Indeed in coordinates consisting of this marked position and an independent form, finite-index restrictions are clopen congruence tests. The weak limit of the marked measure times the unweighted measure on these coordinates is their product. For example the mark of simultaneous absence at $`h,3h`$ has density at least $`(1-F(h)-F(3h))_+`$. The marginal at $`3h`$ is indeed $`F(3h)`$, by change of variables onto the progression of multiples of three.

The tests from Section 2 hold almost surely in this joint law at primitive pairs. One can first restrict by the primes up to $`P`$, an open and closed condition, and bound the pairs with a larger common prime by $`O(N^2\sum_{p>P}p^{-2}+N\log N)`$ on a bounded box. Then let $`P`$ tend to infinity. Boundary lines cost zero measure.

Condition at a label pair on absence of $`q`$, wherever $`F(q)<1`$. The observation above gives pairwise independence of marks in distinct remaining directions. We need no fourfold independence. For a $`B`$ row write

```math
X=F(h),\qquad Y=F(q-h),\qquad
A=\mathbf1_{1-d<x<C/3} F(3h),\qquad
D=\mathbf1_{2(Q-x)\le C} F(2(q-h)).
```

At most one of $`A,D`$ can be nonzero. Put

```math
L=(1-X-A)_+(1-Y-D)_+.
```

Conditional vacancy probability is at least $`L`$ by the arbitrary-mark observation, grouping the extra term with the mark in its direction. The successor must have both ordinary marks present if the parent is empty. Their means are $`X'=F(2h)`$ and $`Y'=F(q-2h)`$, so

```math
L\le X'Y',\qquad X+Y+A+D-1\ge XY-L. \tag{2}
```

The second inequality is direct since subtracting $`A,D`$ decreases $`(1-X)(1-Y)`$ by at most $`A+D`$. In $`T`$ let $`m`$ be the sum of the four candidate densities. Nonemptiness and conditional independence of the two ordinary marks give

```math
m-1\ge XY. \tag{3}
```

For the low pair condition one has $`F(u)+F(2u)\ge1`$ almost everywhere in $`0<u<c`$ by the same change of variables. All the inequalities of this section hold for arbitrary limiting densities $`F`$ obtained this way.

## Finite arithmetic tests

Run `python3 -IB check_rows.py 180` to [test the displacements](check_rows.py), the fold, the low pair partition and disjointness of images. This checks 1,899 denominators with $`8\le N\le180`$ and $`0<d\le0.35`$, including 185,876 rows away from the specified boundaries and 315,688 tests of the one-hit displacement. This is a finite consistency check of the arithmetic.
