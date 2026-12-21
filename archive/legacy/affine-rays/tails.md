# Suppressing the structural list on a segment

[Main results and proof index](README.md)

We work under the [contradiction hypothesis](README.md#2-the-contradiction-hypothesis). Fix $`R>1`$ and $`0<\epsilon<1/10`$. We will use the same choices for every $`|s|\le R`$. With the weights and target times of [Projection](projection.md), we show

```math
\limsup_{n\to\infty}
  \left\langle V_1\,
1_{\{\text{a structural hit at }t_{a,j}+s/(NB)\}}
\right\rangle_n\le 20\epsilon.
\tag{1}
```

The brackets denote expectation at the joint limit in $`N`$ averaged over a fixed finite set of repetitions $`a`$ and over $`j\in J_n`$. Here $`B`$ is the speed scale of the initial minimal prefix.

## 1. The order of choices

Take finitely many structural parts leaving unsigned density less than $`\epsilon`$ and represent their $`b`$ classes. Obtain the constants $`\kappa_i`$ in the hypothesis, including $`\kappa_i=1`$ in dimension one. Set $`K=\prod_i\kappa_i^{-1}`$. All these choices are fixed before $`n`$, in particular before any choices of the rational vertical grids.

Enlarge the finite list of parts until the remaining unsigned density is less than $`\epsilon/K`$. Split this enlarged list into the initial list, consisting of **all** its parts in the represented classes, and the middle list consisting of its other parts. In particular the middle list has density less than $`\epsilon`$ and involves only unrepresented classes. No new class has been added to the marker system.

Choose $`0<\delta<1/10`$ sufficiently small for the initial list as below, depending on $`R,K`$ and the fixed parts. Choose a finite number $`M`$ of repetitions with $`K/\sqrt M<\epsilon`$. Use [Families](families.md) for the represented classes, with any fixed $`0<\xi<1`$, and [Lifting §1](lifting.md#1-the-quantities-to-compare) for the comparison primes and time multipliers. At fixed $`n`$ take the $`M`$ distinct activation primes $`p_a`$ sufficiently large for §4 below. They may be required in a fixed progression $`1\bmod m`$ chosen there. Use $`D=\prod_a p_a`$ and $`Q`$ as in [Lifting (2)](lifting.md#1-the-quantities-to-compare), making $`Q`$ divisible by $`D\cdot\mathrm{lcm}_{j\in J_n}j`$.

In the source markers at $`\theta`$ use

```math
z_0=\delta/(5Q),\qquad z_0<z<3z_0/2,\qquad
|x|<\alpha\le \delta/(2Q).
```

The limiting normalized speed of a zero-layer index at position $`x`$ in class $`i`$ is a linear function $`\lambda_i(x)`$. Take $`\alpha`$ so small that

```math
R|\lambda_i(x)|<z_0/2
```

throughout these windows. Let $`T=\lceil2/z_0\rceil`$. Choose the positive-measure good sets of horizontal data for the missing bits at this $`\alpha,T`$. The vertical unit cutoffs and projection primes are chosen successively as in [Projection §2](projection.md#2-the-projection-estimate) and [Families §3](families.md#3-projection-choices-after-the-windows). We give the extra conditions on the cutoffs in §3.

For the estimates it is convenient to use the probability on the source configurations and an explicitly chosen tuple of markers obtained by summing over the eligible markers with factor $`1/M_i`$ in each represented class. Here $`M_i`$ is the ordinary mean number of markers in class $`i`$, unrelated to the repetition count $`M`$. Denote this probability by $`\mathbb P_o`$. It has marginal density $`O^{(1)}=\prod_i O_i`$ on the configurations. On this enlarged space the further weight

```math
w=\prod_i r_i(c_i)/f_i(x_i,u_i)
```

gives exactly the measure with density $`V_1`$ on configurations. It satisfies $`0\le w\le K`$ and $`\mathbb E_o w=1+o(1)`$ by the choices in [Projection (4)](projection.md#2-the-projection-estimate), taking all the projection errors to zero as $`n\to\infty`$. The unmarked law in $`\mathbb P_o`$ remains a product over classes, with no change at unrepresented classes. The choice of markers uses only ordinary information, so all conditional laws given that information still apply.

## 2. The initial list and hits off the marked lines

At the target time $`t_{a,j}=p_a j\theta`$ put $`h=Q/(p_a j)`$. The marked column has an integral primitive representative with real position $`(h x,Q z)`$ and finite original coordinates $`(h u,Q l)`$. Indeed the source column at $`Q\theta`$ has coordinates $`(u,Q l)`$, and the vertical unit restrictions at primes of $`Q`$ give primitivity after this change. The real horizontal and vertical norms are both below $`\delta`$.

Under $`\mathbb P_o`$ its distribution with the ordinary target lattice is ordinary primitive incidence restricted by conditions on this one column alone, then normalized. In fact the [rational time change](../rational-rays/denominators.md#1-rational-changes-of-time) preserves the ordinary measure and bijects the source candidates with the target primitive columns having the indicated reverse horizontal divisibility and window conditions. Include any additional layers in this argument with their ordinary affine law. Thus, given the target column and its finite coordinates, independent rational linear columns have the [ordinary full intensity](../central-rays/profile.md#2-independent-columns-at-a-marked-primitive-vector) when the dimension is at least two. At any nonzero layer the same assertion holds in every dimension by [uniformity of the offset columns](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). In dimension one the zero layer has no retained parts.

On the initial list the probability in $`\mathbb P_o`$ of **any** hit off the marked lines, over the whole segment, is $`O(\delta)`$ with constant depending only on the initial list and $`R`$. Ignore all selections, use the fixed compact windows containing these hits and use a common multiple of the finitely many denominator bounds. Any point in question produces $`\gg1/\delta`$ distinct points in a fixed enlargement by repeatedly adding the short primitive marker. They stay off its line and in the same layer. Their expected number is bounded uniformly by the preceding intensity. This proves the claim by summation. Take $`\delta`$ small enough to make the cost after multiplication by $`K`$ less than $`\epsilon`$.

For the part beyond the enlarged list its expected number of actual hits off the marked lines, at each displacement $`s`$, is at most $`2\epsilon/K`$ in $`\mathbb P_o`$. Indeed apply the ordinary [conditional horizontal density formula](../progressions/incidence.md#1-conditional-counts) to the columns of each part with the indicated finite integrality and the real error condition $`|e+s\lambda(x,k)|\le1`$. Here $`\lambda(x,k)`$ denotes its limiting velocity. Integrating the errors over an interval of length two gives twice the unsigned density by the full intensity. Unrepresented classes have the unchanged law throughout. Sum over finite collections and increase the collection. In the original unweighted limit no hits have escaped this countable description, since at each fixed time and displacement the probability of a hit in a remaining tail is bounded in upper limit by twice the tail density. This null-event assertion persists under the changes of probability at fixed parameters. Thus this cost after multiplication by $`w`$ is at most $`2\epsilon`$.

## 3. Removing the proportional hits

Consider all zero-layer parts in one represented class of dimension $`d\ge2`$, including any later parts. Write $`\Phi(x',u')`$ for the sum of their limiting horizontal selection densities in real and finite coordinates with the integral lattice normalization, as in [the central ray profile](../central-rays/profile.md). This is nonnegative and integrable over $`\mathbb R^d\times\mathbb A_f^d`$, with integral the total assigned zero-layer density. All such intensity statements can first use a finite collection with a common denominator, and then use monotone convergence.

A hit proportional to the marker has horizontal variables $`(t x,t u)`$ for some nonzero rational $`t`$, vertical residue condition $`t Ql/h\in\widehat{\mathbb Z}`$ and real error condition

```math
|t|\ |p_a j z+s\lambda_i(x)|\le1.
```

Thus $`|t|\le T`$. For integral $`t`$ this hit is impossible when $`w>0`$ by the choice of the missing bit, which refers to the original horizontal index of the marker. The incidence interpretation holds simultaneously at all fixed rational multiples by the correspondence of rational columns and the conditional line laws. In particular the implication about the integral multiples holds in the limit because it holds on each fixed part for all sufficiently large $`N`$ before passage to that limit.

We remove the nonintegral terms using [the denominator calculation of Central rays §4](../central-rays/profile.md#4-removing-the-nonintegral-proportional-terms). Let $`L=Ql`$. The vertical unit conditions are imposed through $`P_{0,i}`$ except at earlier projection primes. Given the horizontal finite variables, at any prime without a unit restriction $`L`$ has integral Haar law, possibly conditioned to be a unit by primitivity. Thus the probability of any divisibility of $`L`$ by an earlier projection prime is at most the sum of their reciprocals. With the bounded number of primes from [Families §3](families.md#3-projection-choices-after-the-windows), choose them sufficiently large for this combined probability over all classes, multiplied by $`K`$, to be less than $`\epsilon`$.

All remaining nonintegral $`t=a/b'`$ in lowest terms have $`b'>1`$ supported on primes larger than $`P_{0,i}`$, since $`b'\mid L`$ is necessary. At each prime dividing $`b'`$ the vector $`u`$ has a unit coordinate there by primitivity of $`(u,L)`$. Therefore the finite denominator of $`tu`$, meaning the least positive integer making this vector integral, is exactly $`b'`$.

After all preceding projection choices, and before taking $`P_{0,i}`$, the good set with horizontal congruences has fixed positive measure. The marginal law of $`(x,u)`$ of the chosen marker in $`\mathbb P_o`$ has density bounded by a constant $`C_i`$ independent of $`P_{0,i}`$. In fact the factors for the required vertical units cancel in normalization. On the other primes the probability of primitivity given $`u`$ is a product of factors $`1-1/p`$ at the primes for which $`u`$ is zero modulo $`p`$. This product is bounded below by the one with all primes included, positive almost everywhere since $`\sum_p p^{-d}<\infty`$. Its integral over the fixed positive-measure set is positive. Also the conditional cost of $`b'\mid L`$ is at most $`1/b'`$.

The conditional mean of a selection on the line before inserting $`w`$ is the empirical density $`\Phi(tx,tu)`$ with the integrality and error tests. In bounding the contribution from nonintegral terms we may simply replace $`w`$ by $`K`$. Change variables from $`(x,u)`$ to $`(t x,t u)`$, whose real and finite Jacobians cancel. For each denominator $`b'`$ there are at most $`2Tb'`$ numerators. The resulting cost is bounded by

```math
2K T C_i
\sum_{b'>P_{0,i}}\int_{\operatorname{den}(u')=b'}
\Phi(x',u')\,dx'\,du'.
```

This tends to zero by integrability and disjointness of the shells. Choose the cutoff at its allowed stage to make the sum of these bounds over classes less than $`\epsilon`$. This choice may depend on the preceding horizontal congruences. The later ones impose no further restrictions on this marker.

## 4. Repetitions on unrepresented classes

Use the finite middle list of total density less than $`\epsilon`$. Each of its classes is unrepresented. At the target time its ordinary conditional mean number of hits, given the full unmarked observations, is the sum of the horizontal selection probabilities at the eligible points. Denote this sum capped at one by $`H_s`$. It is a function of the ordinary data of the middle classes only, bounded by one and of mean at most $`2\epsilon`$. As $`s`$ varies in $`[-R,R]`$ these functions form a compact subset of $`L^2`$. Indeed each point's error test varies continuously in $`s`$ except for endpoint equalities of probability zero at any given $`s`$. The tests use a fixed compact collection of windows, with finitely many points almost surely. Apply bounded convergence after the cap.

For all $`s`$ and each $`j\in J_n`$, choose the activation primes so that

```math
\left\|\frac1M\sum_a H_s(p_a j\theta)-\mathbb E H_s\right\|_{L^2(\mathbb P_o)}
  \le M^{-1/2}+3\epsilon/K. \tag{3}
```

Here $`H_s(t)`$ means the ordinary test evaluated at the observations of time $`t`$. To see (3), approximate the compact family within $`\epsilon/K`$ in $`L^2`$ by a finite list of bounded tests of norm at most one at a common principal level $`m`$. Use the [prime correspondence](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step) on these factors at the base time $`j\theta`$, with activation primes congruent to one modulo $`m`$. Such primes are arbitrarily large by Dirichlet's theorem. Conditional on the old data, their respective extra lines are independent by CRT, so the average centered at the respective conditional expectations has $`L^2`$ norm at most $`M^{-1/2}`$. The conditional expectations differ from the ordinary means in $`L^2`$ by at most $`\epsilon/K`$ for all sufficiently large primes by the same correspondence. The factors here are finite in number and independent, so the product operator estimate follows by finite sums of products. The base time has ordinary law. The choice of markers in the represented classes does not affect any of these calculations. This proves (3), and in particular

```math
\mathbb E_o\!\left[w\,\frac1M\sum_a H_s(p_a j\theta)\right]
  \le 2\epsilon\,\mathbb E_o w+4\epsilon. \tag{4}
```

To bound the fluctuations of the actual selections, make a negligible deletion. Require $`p_a`$ larger than the fixed denominators and all nonzero layer numerators in the middle list. For each ordered pair of different repetitions $`a,b`$ delete points at time $`p_a j\theta`$ satisfying either

```math
p_a\mid l_a\qquad\text{or}\qquad p_b\mid(u_a,k_a),
```

with finite coordinates $`(u_a,l_a,k_a)`$ at this time. Make these deletions in fixed compact windows large enough for all the displacements. The first test costs $`O(1/p_a)`$ in expected count by ordinary intensity. The second is impossible on nonzero layers and costs $`O(1/p_b)`$ or less on the zero layer. All costs refer to the unselected windows and are unchanged in $`\mathbb P_o`$. Make the total after multiplying by $`K`$ less than $`\epsilon`$ by increasing the prime lower bounds.

For each fixed $`j`$ no rational line in a given source class can now contribute at two repetitions. Otherwise the two finite vectors would satisfy

```math
u_b=t u_a,\qquad k_b=t k_a,\qquad l_b=t(p_b/p_a)l_a
```

for some $`t\in\mathbb Q\setminus\{0\}`$. At $`p_a`$ the first deletion makes $`l_a`$ a unit. Thus $`t`$ is divisible by $`p_a`$ there, implying $`p_a\mid(u_b,k_b)`$ contrary to the second deletion at $`b`$.

Given the ordinary data and marker choices, let $`\zeta_{a,\ell}`$ be the indicator of any retained successful point at repetition $`a`$ on rational source line $`\ell`$, with class included in the index, and let $`m_{a,\ell}`$ be its conditional mean. Use the one-line and two-line laws of [Rational rays](../rational-rays/candidates.md#1-ordinary-data-and-line-colors), including two lines in different classes. The variables corresponding to different lines are pairwise conditionally independent. This uses only the unmarked change of law, before inserting $`w`$. Put $`S_a=\sum_\ell m_{a,\ell}`$. Then

```math
Z=\frac1M\sum_a 1_{\{S_a\le1\}}
\sum_\ell(\zeta_{a,\ell}-m_{a,\ell})
```

has conditional mean zero and variance at most $`1/M`$. All sums involve only finitely many possible points at fixed parameters almost surely. The average indicator of any retained hit is at most

```math
\frac1M\sum_a\min(1,S_a)+Z
  \le \frac1M\sum_a H_s(p_a j\theta)+Z.
```

Multiplying the fluctuation by $`w`$ costs at most $`K/\sqrt M<\epsilon`$. Together with (4) and the deletion this proves the required middle-list bound. Summing §§2–4 gives (1) with room in the constant. The choices are uniform over $`j`$ and $`s`$, and the averaging over $`j`$ requires no independence.
