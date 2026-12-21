# From the three-list score to private divisors

[Main results and proof index](README.md)

Use [the three-list estimate](../positive-grid/sparse.md#1-a-triple-estimate), keeping all hypotheses except for its grid exponent. Here $`B=3.650`$ and we allow a loss $`\eta_N\to0`$ in this exponent. Keep $`2.70<b'<b<2.702`$ as in the [positive fraction theorem](../positive-grid/README.md#1-statement). We prove the same product upper bound. This chapter reduces a violation to an arithmetic system with private divisors, one divisor for each role. The [matrix argument](matrices.md) and [shift argument](shifts.md) extract two alternatives. Both contradict the [determinant theorem](determinant.md) by the [application](application.md).

## 1. Keeping the central level

Suppose one role $`j`$ satisfies

```math
\sup_g |V_j\cap g[1,N^{B-\eta_N}]|=o(N),\qquad \eta_N\to0.
```

Use the score and product measures of the three-list estimate and the private rectangles there. Assume a positive excess of total score on a subsequence. We modify the [coefficient reduction](../positive-grid/volume.md#2-which-triples-need-to-be-counted) slightly so that large retained triples carry the opposite-coefficient divisibility bounds.

Write $`G=\gcd(X_1,X_2,X_3)`$ and $`D=\max_i X_i/G`$. Choose a shortest nonzero integral relation in the maximum norm with fixed tie rule. Write its coefficients as $`a_i`$ and its height as $`h_*`$. Reserve the following portions of the score.

* For $`D\le N^2`$ reserve all of it.
* For $`N^2<D\le N^b`$ require the triple to survive the two preliminary deletions of [the varying-width estimate](../positive-grid/widths.md#2-deletions-at-the-product-baseline), with the exponent going to zero sufficiently slowly. Require $`h_*\le N\log N`$ and $`a_1a_2a_3\ne0`$. For $`D\le N^{2.649}`$ reserve the whole score on these triples. For $`D>N^{2.649}`$ reserve only hits on the central level $`\sum_i a_i m_i=0`$, where the $`m_i`$ are the nearest numerators.

The unreserved part on any rectangle still costs at most the product measure on that rectangle plus $`o(1)`$. Indeed for the unreserved scores charge the product first on the two preliminary families, which are defined by dyadic speeds and gcd comparisons. These deletions apply uniformly on sublists with the same thresholds. On the remaining triples $`D/H=N^{o(1)}`$ for every pair height $`H`$. At fixed Fourier tolerance charge the product plus that tolerance above the fixed multiple of $`N`$ in the [varying-width proof](../positive-grid/widths.md#3-the-other-triples). Every other unreserved triple has $`D>N^{2.649}`$ and nonzero coefficients. Charge the product on its noncentral levels by the slice argument, with summed error $`O(N^{2-2.649})`$ times a constant depending on the tolerance. The only unreserved central scores here have $`D>N^b`$, so their sum tends to zero by that same proof. The product charges concern disjoint families of label triples. Send the tolerance down to zero. As in the original reduction, choose the preliminary deletion thresholds by diagonalization using the uniform estimates for sublists.

The [private rectangle removal](../positive-grid/entropy.md#6-from-score-estimates-to-a-law-on-triples) therefore gives a probability law on the reserved terms, scaled from remaining measures of total mass bounded below. It satisfies the [entropy hypotheses](../positive-grid/entropy.md#1-hypotheses) and the atom bound

```math
\Pr(X_1=x_1,X_2=x_2,X_3=x_3)
  \ll \frac{(1+\log N)^2}{N^2 h_*}\quad (D>N^2) \tag{1}
```

by [the determinant-vector count](../positive-grid/volume.md#2-which-triples-need-to-be-counted). For $`D>N^{2.649}`$ we have in addition the central-level condition. All pair projection, score domination and completion bounds persist up to constant factors.

## 2. Lower bounds on each residual divisor

Write $`[x]=\log_N x`$ at the current $`N`$, and put $`\rho=[D]`$. Take the [entropy construction](../positive-grid/entropy.md#4-comparing-logarithmic-weights), with the frequent-power integer $`P`$, softener $`M_N`$ and cell divisor $`g=g_R`$ there. For each of the six ordered pairs $`i\ne l`$ mark the additional bit

```math
q_{il}^{\,0}+\rho<B-\epsilon,\qquad
q_{il}^{\,0}=\left[\frac{\gcd(X_i,P)}{\gcd(X_i,X_l,P)}\right]. \tag{2}
```

Use these bits **before** the entropy splits, as in [the single extra bit](../positive-grid/volume.md#4-one-extra-bit-in-the-entropy-argument). The initial count increases by a factor at most $`64`$ and the approximation argument allows that change.

For precision fix all tolerances first. On the union $`\mathcal A`$ of retained cells, of probability at least $`3/4`$, write

```math
P_*=\operatorname{lcm}(P,g),\quad
U_i=\gcd(X_i,P_*),\quad U_0=\gcd(U_1,U_2,U_3),
  \qquad c=[G/\gcd(G,g)],\quad u_i=[U_i/U_0].
```

The [logarithmic estimate](../positive-grid/volume.md#4-one-extra-bit-in-the-entropy-argument) holds on every union $`A`$ of retained cells, using $`\mathbb E_A f=\mathbb E[1_A f]`$:

```math
\mathbb E_A F_i\ge2\mathbb E_A C_{il}-\zeta,\quad
F_i=[U_i/\gcd(X_i,g)],\quad
C_{il}=[\gcd(X_i,X_l)/\gcd(X_i,X_l,g)].
```

Consequently $`\mathbb E_A u_i\ge\mathbb E_A c-\zeta`$. Indeed $`C_{il}\ge c`$ and $`F_i\le u_i+c`$ pointwise.

We record the approximation errors, using absolute rather than conditional expectations.

* Outside a set of arbitrarily small probability in $`\mathcal A`$, $`g`$ divides all three labels. This uses the three bounds on simultaneous divisibility in the entropy construction. There $`c+\rho\ge B-\eta_N`$ except on probability $`o(1)`$, since otherwise $`X_j/g\le N^{B-\eta_N}`$. For fixed parameters there are boundedly many cells, so the marginal atom bound and the grid hypothesis apply to these cell-dependent integers.
* The expected weight of powers dividing $`G`$ outside $`P`$ is arbitrarily small by the rare-power estimate. The expected weight of powers dividing two specified labels and missing the third is also arbitrarily small. Indeed outside $`P`$ use the same rare-power estimate. Inside $`P`$, if such a power $`q`$ has $`q^-=q/\gcd(q,M_N)`$ still missing the third label, apply the uniform private-event hypothesis with $`q`$ and sum with logarithmic weights. Such powers dividing a label are at most $`N^C`$, and $`[P]`$ is bounded at fixed parameters. The remaining powers cost at most $`[M_N]`$ at each label, as there are at most $`\nu_p(M_N)`$ extra levels at prime $`p`$.
* On $`g\mid X_i,X_l`$, the ratio in (2) is unchanged on replacing $`P`$ by $`P_*`$. Indeed all levels added are shared. The difference

```math
u_i-\left[U_i/\gcd(U_i,U_l)\right]
  =[\gcd(U_i,U_l)/U_0]
```

is bounded by the weight of powers dividing two labels and missing the third. All exponents in this comparison are bounded by the original polynomial height exponent.

Thus $`\mathbb E_{\mathcal A}|u_i-q_{il}^{\,0}|`$, $`\mathbb E_{\mathcal A}(B-c-\rho)_+`$ and $`\mathbb E_{\mathcal A}[G/U_0]`$ can all be made arbitrarily small. Choose their errors and $`\zeta`$ below $`\epsilon^2`$. Apply the expectation comparison to the union of retained cells where (2) holds for one specified pair. It gives

```math
\epsilon \Pr(A)\le 3\epsilon^2.
```

Consequently, as $`\epsilon`$ goes to zero sufficiently slowly, after a loss of $`o(1)`$ probability inside $`\mathcal A`$ we have uniformly there

```math
\begin{aligned}
  q_{il}:=\left[U_i/\gcd(U_i,U_l)\right]
  &\ge B-\rho-o(1)\quad(i\ne l),\\
  [X_i/U_i]&\le \rho-u_i+[G/U_0]
    \le 2\rho-B+o(1)\le1.754+o(1).
\end{aligned} \tag{3}
```

Moreover $`\gcd(X_i,X_l)/G=N^{o(1)}`$ for all pairs outside probability $`o(1)`$ by the second approximation error, since its logarithmic weight is precisely the weight of powers dividing that pair and missing the third. In the same slow diagonal choice ensure that $`P_*`$ and all its divisors together have $`N^{o(1)}`$ possible values. This is possible since at fixed parameters $`P_*`$ is polynomially bounded and has only boundedly many possibilities across cells. We only use the divisor bound at fixed parameters before diagonalizing.

## 3. The coefficient exponent

Use the [two-coefficient lattice](../positive-grid/volume.md#3-a-large-modulus-forces-a-long-residual-factor) with these $`P_*`$. On (3) the first family $`D\le N^2`$ has negligible probability. Indeed $`q_{il}\ge1.650-o(1)`$ there and $`X_i/\gcd(X_i,X_l)`$ is divisible by $`Q=U_i/\gcd(U_i,U_l)`$. At fixed $`X_l`$ there are at most $`N^{.350+o(1)}`$ choices of $`X_i`$ by the height bound, the possible $`U_i,U_l`$, and the divisor bound on $`\gcd(X_i,X_l)`$. Apply the pair atom bound.

On the second family we claim, outside probability $`o(1)`$,

```math
[h_*]\ge q_{il}-o(1). \tag{4}
```

To exclude a fixed positive gap, use dyadic $`L\le h_*<2L`$ and fix $`U_i,U_l`$ and the other two labels $`X_l,X_r`$. The coefficient pair $`(a_l,a_r)`$ lies in the lattice given by $`sX_l+tX_r\equiv0\bmod U_i`$, of determinant at least $`Q`$. Each pair allows only $`N^{o(1)}`$ completions by divisibility since $`a_i X_i\ne0`$. If the lattice points of size at most $`2L`$ span two dimensions their number is $`O(L^2/Q)`$. This gives negligible mass by (1) when $`[h_*]`$ is below $`q_{il}`$ by a fixed positive amount. If the span is one-dimensional and its lattice generator has norm above $`N^{.02}`$ then the $`O(L N^{-.02})`$ possible pairs also suffice.

For a smaller generator $`(s,t)`$ with both entries nonzero, fix it and $`X_r`$. Then $`X_l/U_l`$ is confined to a residue class of period at least $`Q/|s|`$. This is at least $`N^{.928-o(1)}`$ by (3), since $`B-\rho\ge .948`$. By the second inequality in (3) there are at most $`N^{.826+o(1)}`$ choices of $`X_l`$. Summing over the $`O(N^{.04})`$ generators and $`O(N)`$ labels $`X_r`$ gives at most $`N^{1.866+o(1)}`$ pairs. Each allows $`O(L)`$ coefficient pairs, again negligible by (1). Axis and zero-dimensional cases have no valid coefficients. The savings absorb the simultaneous divisor choices from §2. This proves (4).

It follows from (3)–(4) that

```math
\rho\ge3.650-[h_*]-o(1)\ge 2.650-o(1).
```

In particular all remaining mass uses the central level in §1.

## 4. The weighted family

The probability law still gives total mass bounded below on the remaining triples. Use the [displacement reduction](../long-paths/reduction.md#3-weights-and-displacements). We recall why its conclusions are uniform here. The full hit radii are bounded by a fixed multiple of $`1/N`$. Discard central hits of positive pair displacement below $`(H/N)/L_N`$ at any of the three pairs, with $`L_N\to\infty`$ subpolynomially. A fixed positive displacement for a pair costs $`O(1/(NH))`$ before summing its completions. The completion cap therefore makes the total loss $`O(1/L_N)`$. The normalization of the law is bounded, and rectangle removal and later restrictions only decrease the original scores apart from this normalization.

The displacement identity gives $`|a_i|=h_*N^{o(1)}`$ in each role, since the preliminary deletions ensure $`D/H=N^{o(1)}`$. It also bounds the total mass over completions with $`d\mid a_i`$ at either fixed opposite pair by $`N^{-2+o(1)}/d`$. Indeed the pair displacement is a nonzero multiple of $`|a_i|/u`$ with $`u`$ the pair gcd divided by $`G`$. Sum the displacement estimate over multiples of $`d/\gcd(d,u)`$ and over $`u\le N^{o(1)}`$. By (1) multiply the remaining masses by $`N^2`$ divided by a sufficiently large constant times $`(1+\log N)^2`$ to obtain weights at most $`1/h_*`$ of total $`N^{2-o(1)}`$ with the opposite divisor bounds. All three labels are distinct since the centers are distinct. Using the union of the three lists only changes the size bound by a fixed factor, absorbed by rescaling the asymptotic parameter.

Fix simultaneous values of $`U_1,U_2,U_3`$ and dyadic ranges of $`D,h_*`$ retaining weight $`N^{2-o(1)}`$. This uses the divisor count in §2. Pass to subsequences for the limiting exponents, and write $`h_i=a_i`$ for the relation coefficients.

Consequently we obtain weighted triples of total weight $`N^{2-o(1)}`$, with a primitive relation $`\sum_i X_i h_i=0`$, $`[D]=\mu`$, $`[|h_i|]=\alpha`$ at all three positions, and

```math
\tau=1-\alpha\ge0,\qquad 2.650+\tau\le\mu\le2.702.
```

Brackets denote limiting exponents, with uniform subpower errors. The case $`\alpha=1`$ is already impossible by the [weighted consequence of the quadratic threshold](../cube-charts/README.md#1-the-result). Hence $`\tau>0`$.

Recall $`U_i=\gcd(X_i,P_*)`$ and $`U_0=\gcd(U_1,U_2,U_3)`$ in §2. All their values have subpower many possibilities. We may also fix $`G`$ at subpower cost since $`U_0\mid G`$ and $`[G/U_0]=o(1)`$ there. Divide all speeds by $`G`$. Put

```math
Q_i'=\frac{U_i}{(U_i,G)},\qquad
Q_i=\frac{Q_i'}{\gcd(Q_i',\prod_{l\ne i}Q_l')}.
```

Then $`Q_i`$ divides $`X_i/G`$, the $`Q_i`$ are pairwise coprime, and the removal from $`Q_i'`$ to $`Q_i`$ is subpower by the pair gcd condition. Their exponents $`u_i`$ agree with both $`[U_i/U_0]`$ and $`[U_i/(U_i,U_l)]`$ up to vanishing losses for each $`l\ne i`$. Thus by (3)–(4) above

```math
.948\le B-\mu\le u_i\le\alpha.
```

Write $`X_i/G=Q_i n_i`$. After fixed permutations and dyadic cuts we have a family of $`N^{2+\alpha-o(1)}`$ distinct solutions of

```math
\sum_i Q_i n_i h_i=0
```

on three lists of $`N^{1+o(1)}`$ or fewer labels $`n_i`$ each. The count follows by the weight cap $`N^{-\alpha+o(1)}`$. The two fastest roles, say $`1,2`$, have equal speed exponent $`\mu`$ by the equation, since all $`|h_i|`$ have the same exponent. Thus, with $`\beta_i=[n_i]`$ and $`\delta_i=\alpha-u_i`$,

```math
\beta_i=\mu-u_i\quad(i=1,2),\qquad
1.650+2\tau\le\beta_i-\delta_i\le\beta_i\le1.754
  \quad(i=1,2),\qquad
0\le\delta_i\le.052\quad(i=1,2,3).
```

We can assume uniformly for $`i\ne l`$ that

```math
(Q_i n_i,Q_l n_l),\quad(h_i,Q_l),\quad(h_i,h_l)=N^{o(1)}.
```

For the last two gcds, at the fixed pair opposite $`i`$ discard $`h_i`$ with large gcd with either speed of that pair. List the divisors of the fixed speeds and apply the opposite divisor bound at each divisor above a fixed power of $`N`$, then let the exponent tend to zero slowly. This handles the second gcd directly. The third divides the speed in the remaining slot by the primitive relation, so the deletion handles that one too. Perform the weight deletions before passing to the solution count.

This completes the reduction. In particular the third normalized speed is at most $`N^{\mu+o(1)}`$ but we need no matching lower bound for it.
