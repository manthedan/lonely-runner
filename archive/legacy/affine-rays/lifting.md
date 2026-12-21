# Sparse pair counts under rational changes of time

[Main results and proof index](README.md)

We use [the prime and pair families](families.md) and the marker notation of [Projection](projection.md). All limits with fixed finite choices use $`N\to\infty`$ first. The later limits will take $`n\to\infty`$ with the number of classes, $`K=\prod\kappa_i^{-1}`$ and the projection tolerance $`\xi`$ fixed.

## 1. The quantities to compare

At each $`n`$ choose a nonempty finite set $`J_n`$ of positive integers with

```math
\max_{p\in\mathcal C_n}
|pJ_n\triangle J_n|/|J_n|\to0,
  \qquad |qJ_n\triangle J_n|/|J_n|\to0\quad(q\in\mathbb N\text{ fixed}).
\tag{1}
```

For instance take the products of the primes up to $`\max(P_n,n)`$ with exponents from zero to $`n`$. Take a fixed finite number of repetitions with distinct activation primes $`p_a`$ outside all prime divisors of the time multipliers and all comparison primes. Set $`D=\prod_a p_a`$. Use the target times $`t_{a,j}=p_a j\theta`$. At this stage require

```math
p^{2+\max_{j\in J_n}\nu_p(j)}\mid Q
  \quad(p\in\mathcal C_n),\qquad
D\cdot\mathrm{lcm}_{j\in J_n}j\mid Q. \tag{2}
```

The integer $`Q`$ and the primes $`p_a`$ can vary with $`n`$. Use the marker laws of [Projection §1](projection.md#1-candidates-with-rational-vertical-coordinate). Write

```math
V_i=\prod_{k\ge i} F_k,\qquad O^{(i)}=\prod_{k\ge i} O_k.
```

We have $`0\le V_i\le K O^{(i)}`$ and $`\mathbb E O^{(i)}=1`$. In particular all these ordinary densities are measurable in the linear observations of the live classes $`k\ge i`$ at the time $`\theta`$, or equivalently at any fixed target time $`t_{a,j}=p_a j\theta`$ by [the rational change of time](../rational-rays/denominators.md#1-rational-changes-of-time). Here the ordinary densities are $`O^{(i)}`$. The weights $`V_i`$ may also depend on the actual selections.

Take sparse test intervals $`I_v,J_v'\subset[-C,C]`$ for a fixed $`C\ge1`$, including empty intervals. At time $`t`$ let $`Y_R(A;t)`$ count ordered pairs of distinct sparse winners with labels in an ordered subfamily $`A`$, with errors

```math
N(vt-l)\in R I_v,\qquad N(wt-l')\in R J_w'
```

for a real scale $`R>0`$. Keep the original internal winner masks. This scale multiplies the intervals. Let

```math
M(A)=\lim_N\frac1{N^2}
\sum_{(v,w)\in A}\omega_v |I_v|\,\omega_w |J_w'|,
```

where $`\omega_v`$ denotes the original winning fraction. Pass to further subsequences as needed. Use the same symbol $`A`$ for a finite Boolean combination of cylinder rectangles on sparse signatures and its interpretation on the labels.

Write $`\langle\cdot\rangle_n`$ for expectation in the joint limiting law averaged uniformly over $`a`$ and $`j\in J_n`$, evaluating the sparse variable at $`t_{a,j}`$ and the markers at $`\theta`$. For $`A=L_{i,n}`$ we will prove, at each fixed stage $`i`$,

```math
\langle V_i Y_1(A)\rangle_n -(\mathbb E V_i) M(A)
  \longrightarrow0. \tag{3}
```

The weights are the same for all multipliers and repetitions at this $`n`$. No independence between sparse pairs and the actual selections is assumed.

## 2. Displacement bounds after ordinary conditioning

At any target time, condition only on the ordinary linear observations of the live classes, with all their principal levels. By [conditional pair moments](../joint-moments/README.md) at the [five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint),

```math
\mathbb E[Y_R(A)\mid Z]=R^2 M(A). \tag{4}
```

Use the same identity on every rectangle in a finite partition. The expected counts of single wins on arbitrary sublists are also the ordinary means, with conditional variance equal to those means. Every fixed target time has the ordinary uniform-time law since the transformed period eventually contains whole periods of every fixed level and the sparse counts.

We also use the [residue variant for all labels](../affine-gram/README.md#2-distinct-pulled-back-centers), with no shift or dilation. With any fixed modulus $`b_0`$ the pair means with prescribed numerator residues are the products of the means with those residues. A single fraction of admissible numerators is computed on $`\mathrm{lcm}(v,b_0)`$. Dropping the two winner masks in the resulting **formula for the means** gives an upper bound in which the two residues are uniform and independent. Thus for any nonnegative function of the two numerator residues and the two labels, specified by finitely many rectangles per residue pair, the conditional mean of the weighted count is bounded by the limit of

```math
\frac{4C^2 R^2}{N^2}
\sum_{(v,w)\in A}
\mathbb E_{l,l'\bmod b_0} \text{weight}(v,w,l,l').
\tag{5}
```

The assertion for a finite set of residues and label tests is interpreted on every joint subsequential limit. These bounds still hold after multiplication by $`O^{(i)}`$ and integration.

For each fixed comparison prime $`p`$ put $`r_p=\nu_p(\gcd(v,w))`$ and

```math
d_p=(v/p^{r_p})l'-(w/p^{r_p})l.
```

We use (5) for tests involving $`d_p\bmod p^2`$ at all comparison primes, even when $`r_p`$ grows with $`N`$. Here are details. At fixed $`p`$ record the residues modulo $`p^2`$ of the two unit parts of the labels separately. The other information needed is the comparison of their valuations and whether their difference in absolute value is zero, one or at least two. Each comparison $`\nu_p(v)\le\nu_p(w)+c_0`$ with fixed integral $`c_0`$ can be sandwiched by bounded unions of rectangles with difference of size at most $`\eta N^2`$. Sort the $`v`$ labels by valuation, partition into successive blocks of size at most $`\eta N`$, and for each $`w`$ use all the blocks up to its cutoff, omitting or including the single partial block. Rounding block lengths has no effect for large $`N`$. Take a common partition for all the finitely many comparisons and let $`\eta\downarrow0`$. The cost of the ambiguous rectangles is controlled by (4) with the unrestricted residue test. This proves (5) in the stated generality, using $`b_0=\prod_{p\in\mathcal C_n}p^2`$.

In (5) the random residues $`d_p\bmod p^2`$ are uniform and independent over $`p`$, since at least one of the two coefficients is a unit and the Chinese remainder theorem applies. In particular if $`T`$ is **any** subset of $`\mathcal C_n`$ and $`H=H_n`$, then

```math
\begin{aligned}
  \mathbb E\left[\sum_{Y_R(A)}
    \left|\sum_{p\in T} (1_{\{p\mid d_p\}}-1/p)\right|\ \middle|\ Z\right]
  &\le 4C^2 R^2\sqrt H,\\
  \mathbb E\left[\sum_{Y_R(A)}
    \left(1_{\{p^2\mid d_p\}}+p^{-1}1_{\{p\mid d_p\}}\right)
  \ \middle|\ Z\right]&\le8C^2 R^2/p^2,\\
  \mathbb E\left[\sum_{Y_R(A\cap B_{i,p})}1_{\{p\mid d_p\}}
  \ \middle|\ Z\right]&\le
    4C^2 R^2\Lambda(A\cap B_{i,p})/p.
\end{aligned} \tag{6}
```

Here the sum notation means to weight each counted pair, and $`\Lambda`$ is the limiting pair law of [Families §2](families.md#2-sparse-pair-signatures). In the first line use Cauchy–Schwarz and the variance bound $`H`$.

## 3. A simultaneous lift at a comparison prime

Fix $`p\in\mathcal C_n`$. For $`j_0,pj_0\in J_n`$ set $`t=t_{a,pj_0}`$, so $`t_{a,j_0}=t/p`$. Write $`m=m_i(p)`$, possibly varying with $`N`$. For a pair of labels outside $`B_{i,p}`$ we have $`r=r_p\le m`$. We compare the target at $`t`$ with all the source times

```math
(t+s/p^r)/p,\qquad 0\le s<p^{r+1}. \tag{7}
```

Averaging over these times gives exactly the same weighted integral for this pair as using $`t/p`$, for each of the two weights

```math
U=V_i,\qquad U=K O^{(i)}-V_i. \tag{8}
```

Indeed put $`e=\nu_p(j_0)`$. Let $`B_p`$ be the product of all primes other than $`p`$ at which any of the live markers has a vertical unit condition. Use at $`\theta`$ shifts by any integral multiples of $`B_p/p^{m+1+e}`$. On every live class the horizontal speed row is divisible by $`p^m`$, so at time $`Q\theta`$ the vertical change of a column is given by an **integral** linear combination of the horizontal indices, with coefficients divisible by $`pB_p`$, by (2). The real errors can be kept fixed by changing the original vertical integers by this amount. The marker sets including the fractional vertical grids, primitive restrictions, vertical units and horizontal decisions are preserved in both directions. At $`t/p`$ this shift adds $`(j_0/p^e)p_a B_p/p^{m+1}`$. The coefficient in the numerator is a unit modulo $`p`$. Its multiples realize all the shifts of (7) modulo one, which suffices for the sparse counts. This works even if the valuations at the two labels vary arbitrarily.

Here and in the argument below one can justify the use of (7) when the number of its shifts grows with $`N`$ by doing the shift and the summation on label pairs **before** passing to the joint limit. To spell this out, approximate (8) by bounded nonnegative functions of finite marker windows and horizontal decisions. Use boxes and horizontal residue cylinders, finitely many horizontal bits, and bounded approximations to their horizontal weights. Sum at $`Q\theta`$ on the integral columns with the stipulated vertical units and then truncate the resulting nonnegative weights. All such tests are invariant under the shifts above. Primitivity restrictions can be imposed at finitely many primes since the change to the integral vertical coordinate is an integral linear combination of the horizontal ones. The good sets and weights are approximated in the horizontal incidence measure by functions with null boundaries, using the shrinking horizontal meshes. Finite restrictions on a line approximate the missing bit by decreasing limits. Equivalently, in the limiting law each bounded truncation of (8) is approximable in probability by bounded tests of this form. The number of relevant columns in bounded windows is finite almost surely, and all tests at the approximating levels converge in the joint laws on ordinary charts. Uniform integrability of the unweighted pair counts at each fixed scale gives passage to these bounded tests. Finally take increasing truncations in the limiting law, using (4), (6) and $`0\le U\le K O^{(i)}`$. No uniformity in a growing family of conditional laws is needed.

Now suppose the target pair is counted with numerators $`l,l'`$. Set $`v_0=v/p^r`$, $`w_0=w/p^r`$. A lift in (7) has numerators

```math
h=(l+s v_0)/p,\qquad h'=(l'+s w_0)/p.
```

If $`p\mid d_p`$ the integrality conditions select exactly one residue of $`s`$ modulo $`p`$, thus $`p^r`$ lifts. Their errors at the source are divided by $`p`$ and distinct centers stay distinct. We show that if $`p^2\nmid d_p`$, all but at most $`2/p`$ of these lifts still win in both labels.

The gcd tests away from $`p`$ are unchanged. In particular a label prime to $`p`$ still wins, and for a label divisible by $`p`$ it suffices that the source numerator be a unit there. Indeed a losing test requires divisibility by $`v/\gcd(v,u)`$ for an earlier competitor $`u`$, and a decrease of the gcd cannot create this. At a coefficient $`v_0`$ which is a unit, either $`r=0`$ and $`p\nmid v`$, or $`r>0`$ and $`h\bmod p`$ is uniform as the lifts vary. The same holds with the two labels exchanged. At a nonunit coefficient $`w_0`$, the equality

```math
v_0h'-w_0h=d_p/p
```

forces $`h'`$ to be a unit. This proves the assertion including the case $`r=0`$.

It follows for $`U`$ in (8) that

```math
\begin{aligned}
  p\,\mathbb E[U Y_{R/p}(A;t_{a,j_0})]
  &\ge \mathbb E\left[
    U\!\sum_{Y_R(A\setminus B_{i,p};t)}
    (1-2/p)1_{\{p\mid d_p,\ p^2\nmid d_p\}}\right].
\end{aligned} \tag{9}
```

In fact the averaging denominator in (7) is $`p^{r+1}`$ and the lift count before exclusions is $`p^r`$. Only a lower bound is used. In particular we did not have to estimate a new pair count with relaxed winner masks after changing probability.

## 4. The scale relation

Put $`G_{n,U}(R)=R^{-2}\langle U Y_R(A)\rangle_n`$, with $`A=L_{i,n}`$. It is nonnegative and bounded by $`4K C^2`$ for every $`R`$ by (4). Average (9) over $`j_0\in J_n`$ with $`pj_0\in J_n`$ and all repetitions. Sum over a subset $`T\subset\mathcal C_n`$ and divide by $`R^2 H_n`$. On the left extend to all multipliers by nonnegativity. On the right the missing targets cost $`o(1)`$ uniformly over $`T,R`$ by (1) and the bound $`4K C^2 R^2/p`$ from (5). Restoring all labels and replacing the remaining lift weight by $`1_{\{p\mid d_p\}}`$ costs at most

```math
O_C(K/H_n)\left(\sum_{p\in\mathcal C_n}p^{-2}
  +\sum_{p\in\mathcal C_n}p^{-1}\Lambda(A\cap B_{i,p})\right)
  =o(1)
```

by (6) and [Families (5)](families.md#4-partitioning-the-pairs). Replacing this indicator in the sum by $`1/p`$ costs $`O_C(K/\sqrt{H_n})`$ by (6). Therefore

```math
\frac1{H_n}\sum_{p\in T}
  \frac{G_{n,U}(R/p)-G_{n,U}(R)}p\ge-o(1) \tag{10}
```

uniformly over all subsets $`T`$. The two possible weights (8) sum to $`K O^{(i)}`$, for which $`G_{n,U}`$ is constant by (4). Thus we also have the upper bound $`o(1)`$ in (10). Taking separately the subsets where the summand has either sign, we obtain for $`G_n=G_{n,V_i}`$

```math
\frac1{H_n}\sum_{p\in\mathcal C_n}
  \frac{|G_n(R/p)-G_n(R)|}{p}\longrightarrow0. \tag{11}
```

The bounds apply at any fixed finite list of real scales and their indicated narrow versions. One may work on countably many scales by extraction.

## 5. Removing the scale

The functions $`g_n(s)=G_n(e^s)`$ are uniformly bounded and equicontinuous with a uniform Lipschitz bound. Indeed changing $`s`$ by $`u`$ with $`|u|\le1`$ costs $`O_C(e^s |u|)`$ in the length of the symmetric difference of each corresponding error interval. Multiply by a length $`O_C(e^s)`$ for the other position and use (4) under the dominating $`K O^{(i)}`$. Splitting each symmetric difference into at most two intervals suffices. The normalization changes by a relative $`O(|u|)`$. This proves the assertion and permits continuous extension from a dense set of scales.

Pass to any subsequence with a locally uniform limit $`g`$. By (11) we can delete primes of total reciprocal sum $`o(H_n)`$ from $`\mathcal C_n`$ so that for every fixed real $`s`$,

```math
\max_{p\text{ retained}}
|g_n(s-\log p)-g_n(s)|\longrightarrow0.
```

Use a sufficiently slowly increasing finite list of rational arguments and sufficiently slowly decreasing tolerance, then equicontinuity. For any fixed $`0<\delta<1/2`$, choose two retained primes as in [Families (2)](families.md#1-a-common-order) and pass to a subsequence with $`\log(q/p)\to t\in[a_\delta,\delta]`$. Compare $`g_n(s-\log p)`$ with $`g_n(s+t-\log q)`$. Their difference tends to zero by equicontinuity, giving $`g(s)=g(s+t)`$ for every $`s`$. Thus $`g`$ has arbitrarily small positive periods and is constant by continuity.

To determine this constant, for $`R\ge1`$ and any single label rectangle $`A'`$ we have

```math
\left|R^{-2}\langle V_i Y_R(A')\rangle_n
  -(\mathbb E V_i)M(A')\right|\ll_C K/\sqrt R.
\tag{12}
```

Indeed before inserting $`V_i`$ and conditionally on the ordinary data, each single count has variance equal to its mean, at most $`2CR`$. Subtract the two means in the product, using conditional Cauchy–Schwarz and domination by $`K O^{(i)}`$. The diagonal term removed in the pair count costs at most $`2KCR`$ before normalization. These estimates give (12). For any fixed $`\eta>0`$ apply (12) to the bounded number of rectangles approximating $`A`$ within $`\eta`$ in [Families §4](families.md#4-partitioning-the-pairs). Both changes cost $`O_C(K\eta)`$ by (4), uniformly in $`R,n`$ for sufficiently large $`n`$. Thus

```math
\lim_{R\to\infty}\limsup_{n\to\infty}
|G_n(R)-(\mathbb E V_i)M(A)|=0.
```

Since every locally uniform limit is constant, (3) follows. This proof used a bounded number of projection primes at fixed $`\xi`$ but no bound on the number of comparison primes or on the common divisibility of the sparse labels.
