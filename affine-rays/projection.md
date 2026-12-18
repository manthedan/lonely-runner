# Removing marked classes by rational shifts

[Main results and proof index](README.md)

This chapter gives the estimate for pairs whose two speeds have high valuation at a chosen prime. We work in joint limiting laws throughout. The prime can be very large, but is fixed before the limit in $`N`$. There is no bound on the exponents of the common divisors.

## 1. Candidates with rational vertical coordinate

Use the linear observations of a finite list of classes. Write $`d_i`$ for the horizontal dimension in class $`i`$, $`P_i`$ for its horizontal frame and $`b_i`$ for the integral row of its speed map on the centered layer. Thus the positions at time $`\theta`$ of a column with original coordinates $`(j,l)`$ are

```math
x=P_i j,\qquad z=N(b_i j\,\theta-l).
```

Write $`(u,l)`$ for the original coordinates at the finite primes. As usual, test a column on each rational line in the frame, reading integrality and divisibility from the finite orientation. Set

```math
m_i(p)=\min_{1\le h\le d_i}\nu_p(b_{ih}).
```

Each $`b_i`$ is nonzero for large $`N`$. Valuations in this chapter can vary with $`N`$. By extraction all comparisons and residues of normalized rows at each fixed prime and precision stabilize.

Fix a product $`D`$ of distinct activation primes $`p_a`$ and a finite set of times

```math
t_{a,j}=p_a j\theta
```

with $`j`$ in a fixed finite set $`J`$ of positive integers coprime to $`D`$. Here $`j`$ in the time subscript denotes a multiplier. Let $`Q`$ be a fixed multiple of $`D\cdot\mathrm{lcm}(J)`$, allowing extra prime powers. Take projection primes $`p`$ outside the divisors of $`DQ`$ and all the multipliers. Take them from a set with the same weak order of the $`m_i(p)`$, ordering the classes accordingly, with ties resolved once. All the parameters so far, including real windows and the choice of good sets below, precede the choice of projection primes.

Take a marker in a bounded real window with $`z_0<z<3z_0/2`$ for a fixed $`z_0>0`$, subject to

```math
u\in\widehat{\mathbb Z}^{d_i},\qquad
Q l\in \widehat{\mathbb Z}.
```

Equivalently this is an integral marker $`(u,Ql)`$ at $`Q\theta`$, with position $`(x,Qz)`$. Require the full column $`(u,Ql)`$ primitive at each prime. For $`d_i\ge2`$ allow arbitrary integral horizontal $`u`$. Take $`(x,u)`$ in a positive-measure good set where the probability $`f_i(x,u)`$ of the missing bit $`r_i`$ is at least $`\kappa_i>0`$. Use a horizontal bit that none of a fixed finite set of nonzero integral multiples of the tested index belongs to the actual centered selection of the class, over all its assigned parts. As with [the line colors](../rational-rays/candidates.md#1-ordinary-data-and-line-colors), its conditional probability is the empirical density at $`(x,u)`$. No primitivity of $`u`$ alone is needed in that conditional law. For $`d_i=1`$ instead take a dummy marker with $`(u,Ql)`$ primitive. Here use $`\kappa_i=f_i=r_i=1`$, and use a window small enough that there cannot be two independent integral markers at $`Q\theta`$, for instance $`|x|,Qz<1/3`$.

In each class we may also require $`Ql`$ to be a unit at all primes through a fixed cutoff $`P_{0,i}`$, except for projection primes used at earlier classes. Take $`P_{0,i}`$ large enough to include all prime divisors of $`Q`$. This makes the marker at $`t_{a,j}`$ integral and primitive on multiplying by $`Q/(p_a j)`$, since its vertical coordinate then equals $`Ql`$ and the new horizontal factors divide $`Q`$. The cutoff is chosen separately for each class as specified below.

Write $`M_i>0`$ for the limiting mean number of candidates, after any further congruences below. Define

```math
O_i=M_i^{-1}\sum_c 1,\qquad F_i=M_i^{-1}\sum_c r_i(c)/f_i(x_c,u_c)
```

over the eligible markers. In particular $`0\le F_i\le\kappa_i^{-1}O_i`$. Write $`K=\prod_i\kappa_i^{-1}`$. We require only the ordinary product law and the one-line and two-line conditional formulas. They give $`\mathbb E O_i=\mathbb E F_i=1`$ and mutual independence of the $`O_i`$. They apply to the full horizontal bits and to measurable good sets, by finite chart and cylinder approximation. For $`d_i\ge2`$ two different lines of this one class have conditionally independent bits given all the ordinary data.

## 2. The projection estimate

Choose finite disjoint sets of projection primes $`\mathcal P_i`$, successively in class order. For $`p\in\mathcal P_i`$, impose a further horizontal restriction in each **later** class $`k>i`$ tied with $`i`$ at this prime. For $`d_k\ge2`$ impose

```math
(p^{-m_i(p)}b_k)u\equiv0\pmod p,\qquad u\not\equiv0\pmod p. \tag{1}
```

For $`d_k=1`$ require $`u\equiv0\bmod p^2`$. No such restriction is placed on class $`i`$ itself. After all restrictions from earlier classes have been included, choose the vertical cutoff $`P_{0,i}`$ in class $`i`$, then take the primes of $`\mathcal P_i`$ larger than this cutoff. All normalizers $`M_k`$ through class $`i`$ are thus fixed before choosing $`\mathcal P_i`$.

Use

```math
V_i=\prod_{k\ge i}F_k,\qquad V_{b+1}=1
```

for $`b`$ classes. Fix $`p\in\mathcal P_i`$. In the sparse pair count $`Y`$ at one of the indicated times take only pairs $`(v,w)`$ in a specified subfamily satisfying

```math
p^{m_i(p)+1}\mid\gcd(v,w). \tag{2}
```

Keep the winner masks of the full sparse list. The subfamily can be any fixed finite Boolean combination of rectangles with label sets varying with $`N`$. Intervals in each position may depend on the label within a common fixed bounded window. For every fixed $`A>0`$,

```math
\left|\mathbb E\big[(V_i-V_{i+1})\min(Y,A)\big]\right|
  \le A K\,\eta_i(p)+O(KA/p), \tag{3}
```

where $`\eta_i(p)\to0`$ as $`p\to\infty`$ with class $`i`$ data fixed. In particular the bound is independent of all the later $`M_k`$. For the test one we have

```math
|\mathbb E(V_i-V_{i+1})|\le K\eta_i(p). \tag{4}
```

Use an extra projection prime if necessary for (4). Thus the mean of the full product is arbitrarily close to one. The same replacement applies inside averages over the indicated times.

For a union of a bounded number of sets (2), assign each pair to the first applicable prime and intersect with the subfamily. One can apply (3) to the disjoint pieces, upper bounding the clipped sum by the sum with each piece clipped. If $`s`$ pieces were used, the latter sum is at most the whole count clipped at $`s A`$. This permits repeated projection with fixed finite cutoffs. Alternatively one can keep the disjoint pieces throughout. The proof also allows a bounded nonnegative test of the qualifying pairs whenever it is unchanged by a shift preserving all qualifying winners and errors. The truncation is important here, since no uniform integrability under arbitrary changes of the ordinary probability is assumed.

## 3. Choosing the congruences

For the good sets in dimension at least two, the extra conditions (1) can preserve positive measure through any fixed finite number of prime choices. In fact at a fresh prime the probability of (1) on integral horizontal vectors is

```math
\pi_{k,p}=(p^{d_k-1}-1)/p^{d_k}\asymp1/p.
```

The normalized indicators minus one for different primes are orthogonal in the horizontal measure on the real window times integral Haar. By Bessel's inequality, the primes for which intersecting a fixed positive-measure set with (1) gives less than half its predicted measure have finite reciprocal sum. Explicitly, the squared norm of the centered normalized indicator is $`1/\pi_{k,p}-1`$ on the finite probability space. An exceptional prime thus contributes $`\gg1/p`$ to Bessel's bound for the fixed good-set indicator on a bounded real window, with the constant depending on that set. The union of these exceptions over the finitely many tied classes still has finite reciprocal sum. Use this argument afresh after each choice. In dimension one the congruence $`p^2\mid u`$ is possible by taking $`Ql`$ a unit at $`p`$. All the vertical unit conditions are compatible with the horizontal choices. In dimension at least two almost every horizontal vector is a nonunit vector at only finitely many primes, since $`\sum_p p^{-d_k}<\infty`$. Thus the required primitivity still leaves positive conditional vertical measure, and the normalizers stay positive. In dimension at least two, conditional on a marker in the ordinary incidence measure, given the horizontal data the finite vertical coordinates $`Ql`$ at omitted earlier projection primes are each uniform, or uniform among units if all horizontal coordinates are divisible by that prime. The chance that any of them is a nonunit is at most the sum of their reciprocals.

## 4. The shifted tests

Put $`m=m_i(p)`$. Let $`L`$ be an integer prime to $`p`$ divisible by every prime in the vertical tests of the classes $`k\ge i`$, including tests fixed later in the construction. This is possible since none of them tests $`Ql`$ for being a unit at $`p`$. When class $`i`$ is a dummy, also take $`L`$ divisible by the full fixed level of the test there, including earlier horizontal congruences. Use

```math
\theta_h=\theta+hL/p^{m+1},\qquad 0\le h<p.
```

At each later class $`k`$ the conditions above ensure that $`b_k u`$ is divisible by $`p^{m+1}`$ on every eligible marker. Its real error stays unchanged and its vertical numerator changes by $`hL b_k u/p^{m+1}`$. This preserves the allowed rational vertical coordinates, the vertical unit tests and the horizontal decisions. It also preserves primitivity. Indeed away from $`p`$ the change in $`Ql`$ is an integral linear combination of the horizontal coordinates locally. At $`p`$ the same holds if $`m_k(p)>m`$. In a tie condition (1) already gives a horizontal unit when $`d_k\ge2`$. In dimension one the extra $`p^2`$ condition makes the change divisible by $`p`$ and preserves $`Ql`$ being a unit. Applying the inverse shift gives

```math
V_{i+1}(\theta_h)=V_{i+1}(\theta).
```

All these transformations are legitimate on the ordinary data of classes $`k\ge i`$, even if $`m`$ tends to infinity. In coordinates at $`Q\theta`$ the vertical correction is an integral row divided by $`p`$, since $`p^m`$ divides every horizontal coefficient. The inverse uses the negative correction. The linear lattices at the two times with all levels thus determine one another by rational changes at a fixed prime. At a fixed level only fixed finer precision is needed, by the [transvection calculation](../joint-moments/prime.md). The same ordinary data at $`\theta`$ and at $`p_a j\theta`$ also determine one another by fixed rational changes of time. Horizontal decisions follow the same rational columns under all these changes, with vertical integrality tested separately. One can verify the transformations in the original coordinates, use joint limits in countably many frame charts and then integrate. Uniform time modulo $`N!`$ is preserved by the additive shifts. Reduction by this period has no effect on any fixed level for large $`N`$.

At the sparse labels of any pair in (2), the shift at $`t_{a,j}`$ adds the **integer**

```math
h p_a j L v/p^{m+1}
```

to the numerator at $`v`$, and likewise at $`w`$. Each error is unchanged and all prime parts of the gcd away from $`p`$ are fixed. If a retained hit becomes ineligible, either the old or the new numerator is divisible by $`p`$. The old winner therefore lies in one of at most two prescribed numerator residues modulo $`p`$ for that label. Conversely use the same argument on the shifted time for a new winner.

At either time the conditional mean of the number of these exceptional winners is $`O(1/p)`$ given all ordinary linear data of the live classes. This follows from the [fixed residue first moment](../affine-gram/README.md#3-shared-centers), since each label in (2) is divisible by $`p`$. The unconditioned bound follows by dropping all winner restrictions. For the shifted time use that the live ordinary systems are mutually readable at both times. Thus the event of any change has conditional probability $`O(1/p)`$ in the joint limit. The constants here depend only on the sparse interval and list bounds. In particular it costs $`O(KA/p)`$ to replace the shifted clipped count by the original one when testing with $`F_i(\theta_h)V_{i+1}`$. Indeed the latter weight is at most

```math
K O_i(\theta_h)\prod_{k>i}O_k(\theta),
```

a function of the live ordinary data of integral $`K`$, by the product law. No discarded class must be read after a shift.

It follows that in the first term of (3) we can replace $`F_i`$ by

```math
\overline F_i=p^{-1}\sum_{h=0}^{p-1}F_i(\theta_h)
```

at the stated cost. For (4) the same replacement is exact. The equalities for these tests in limiting laws follow from the shift identities before passage to the limit, first for finite levels and finitely many horizontal tests.
For this purpose one can first test bounded functions of the joint variables, recovering identical distributions by passage to the limit. Extend to measurable restrictions and then unbounded nonnegative weights within those distributions. Integrability here follows from the displayed domination.

## 5. Variance of the shifted marker

We claim

```math
\mathbb E\left[(\overline F_i-1)^2\prod_{k>i}O_k\right]
  \le \eta_i(p)^2,\qquad \eta_i(p)\to0. \tag{5}
```

For $`d_i\ge2`$ the conditional first moment and every conditional cross product of two shifted incidences depend only on the ordinary data of class $`i`$. Indeed count their terms as rational columns in the common frame at $`Q\theta`$. Each horizontal decision is unchanged. A bit at a rational column can be tested at an integral multiple, pulling its horizontal selection back by the fixed rational division on the corresponding integrality locus. The product of real and finite horizontal Jacobians is one. Distinct lines have conditionally independent bits by [pair incidence](../pair-incidence/README.md#2-conditional-independence), and on the same line the two horizontal vectors coincide. Indeed the shear between the two readings is integral unimodular at every prime other than $`p`$. Both columns in their own readings are primitive. Their rational ratio in the common frame is therefore $`\pm p^j`$ with $`j`$ integral. The restriction $`z_0<z<3z_0/2`$ forces ratio one. In dimension one the weight itself depends only on the ordinary data of the class. Consequently the product over $`k>i`$ in (5) can be removed by independence.

For $`d_i\ge2`$ the contribution of distinct lines to each $`\mathbb E[F_i(\theta_h)F_i(\theta_{h'})]`$ is exactly one. Indeed the conditional means of the normalized bits are one. Use the primitive incidence at $`\theta_h`$ and the [full independent rational column intensity](../central-rays/profile.md#2-independent-columns-at-a-marked-primitive-vector) there, at the common vertical scale $`Q`$. In these coordinates the other test changes its finite vertical variable by a shear with horizontal row $`(h'-h)QL p^{-m}b_i/p`$ and preserves finite Haar measure. Its real position is unchanged in the rational column correspondence. The two intensity integrals therefore give $`M_i^2`$ before normalization.

For $`h=h'`$ the same-line contribution is at most $`1/(\kappa_i M_i)`$. For $`h\ne h'`$ it further requires

```math
p^{-m}b_i u=0\bmod p,
```

because both finite vertical coordinates at scale $`Q`$ are integral. The unnormalized intensity of this restriction is $`O_i(1/p)`$ even on dropping the good-set and previous congruence tests, by primitivity of the reduced row and the fixed real windows. The normalized bit has conditional second moment at most $`1/\kappa_i`$. Thus the extra contribution is $`O_i(1/(\kappa_i M_i^2 p))`$. Averaging proves (5).

In dimension one the indicator of a dummy marker is bounded, since the real window excludes independent pairs and only one primitive sign occurs. At $`Q\theta`$ it is a fixed ordinary test on a finite cover, including the congruences from earlier choices. For two distinct shifts the two linear lattices have index $`p`$ over their intersection, since the shear has a unit numerator modulo $`p`$. Their joint law tends to product Haar on the fixed cover by the [linear shift argument](../joint-moments/prime.md) and [the diagonal orbit calculation](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). The step $`L`$ makes the old level compatible. In particular there is no need for $`p`$ to lie in a specified residue class. The product convergence here uses only the homogeneous diagonal orbit with intersection index $`p`$ tending to infinity. It is uniform over all choices of the unit numerator, by applying the same proof to any sequence. Approximation in $`L^2`$ permits the bounded indicator. Equal shifts have proportion $`1/p`$. This proves (5) again.

Finally Cauchy–Schwarz against $`\prod_{k>i}O_k`$ and (5) give (3) and (4).
