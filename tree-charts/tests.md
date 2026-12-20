# Finite observations for the maximal list

[Results](README.md) · [Several charts](several.md)

We give the tests for Theorem 3. Write $`W`$ as a bit on each point of $`X`$ given by an equivariant selection. The coordinates indexed below are from the original list $`X`$. Put

```math
A_n=(n!)^{-1}K,\qquad L_n=n!K,\qquad I_j=[-j,j).
```

## 1. A displacement statistic

Fix $`j\ge1`$, and for now take an admissible law. Count ordered pairs of different points in the following way. For $`r,m\ge j`$ and each cell $`C`$ of $`A_j/L_m`$ put

```math
\begin{aligned}
  N_{r}(C)=\#\{(i,l):\ &i\ne l,\quad i\in W,\quad
    s_i,s_l\in I_j,\quad z_i\in A_r,\\
  &                 J(z_l)-J(z_i)\in C\},\\
  B_{r,m}&=\sum_{C\in A_j/L_m}\Phi\left(\frac{N_r(C)}{r!}\right),
    \qquad \Phi(t)=\frac{t^2}{1+t}\quad(t\ge0).
\end{aligned} \tag{6}
```

We view these as functions of the input and the chart even outside admissible laws. Both points lie in $`I_j\times A_r`$ because of the displacement condition. For fixed $`r,m`$ the statistic is bounded by the square of the count in that box divided by $`r!`$, integrable for the input. It depends on $`J`$ through the permutations on $`A_r/L_m`$. The omitted dependence on $`j`$ will always be at a fixed value.

The following inequalities hold pointwise for $`r',m'\ge j`$ with $`r'\ge r,\ m'\ge m`$:

```math
B_{r',m'}\le B_{r',m}\le P_{A_{r'}} B_{r,m}. \tag{7}
```

For the first use superadditivity of $`\Phi`$ since $`\Phi(t)/t`$ increases. For the second, the change (1) under $`T_{0,a}`$ preserves every displacement in output coordinates. Thus
$`P_{A_{r'}}N_r(C)= (r!/r'!)N_{r'}(C)`$ by averaging the root restriction over $`a\in A_{r'}`$. Use convexity. Here and below translate the observed bits with the points.

Consequently for any admissible law $`\nu`$ the expectations decrease in both indices. Let $`\gamma_j`$ be the conditional displacement measure in the output finite component for times in $`I_j`$, with root in $`W`$, omitting the self term. Use the full data for the component. Then

```math
\beta_j(\nu):=\lim_{n\to\infty}\mathbb E_\nu B_{n,n}
  =\mathbb E_\nu\sum_{v\in A_j:\,\gamma_j\{v\}>0}
\Phi(\gamma_j\{v\}). \tag{8}
```

Indeed take $`r\to\infty`$ first for fixed $`m`$. Each $`N_r(C)/r!`$ is the average $`P_{A_r}N_1(C)`$ with the same counting rule, allowing $`r=1`$ in that count even if $`j>1`$. By (3) and reverse martingale convergence it tends in mean to $`\gamma_j(C)`$. Use that $`\Phi`$ is Lipschitz.

Then take $`m\to\infty`$. The sum of $`\Phi(\gamma_j(C))`$ over cells equals the integral against $`\gamma_j|_{A_j}`$ of

```math
\frac{\gamma_j(v+L_m)}{1+\gamma_j(v+L_m)}.
```

Its limit gives (8) by dominated convergence. The expected total mass on this region is finite by the output pair law.

Some $`\beta_j(\nu)`$ is positive if and only if some point of $`W`$ belongs to $`Y_F^J`$ with positive probability. In one direction the measure in (8) is dominated by the unrestricted displacement measure in that component. Any atom of positive mass gives observed pairs with positive probability. Conversely an observed pair with root in $`W`$ witnessing recurrence occurs in one of the indicated windows and displacement regions, increasing the time window if necessary. The unrestricted atom remains an atom on enlargement. In that component its displacement belongs to a countable list. Almost surely no pair with root in $`W`$ can realize a member of this list of zero $`\gamma_j`$ mass, by the count expectation and exhaustion of all finite positions of the root. These arguments can be disintegrated using measurable atom lists as in [the finite displacement test](../prime-dual/scales.md#1-time-windows).

## 2. Maximization on finite observations

Let $`p_i`$ be the primes in increasing order and put

```math
\mathcal D_n=\left\{\prod_{i=1}^n p_i^{e_i}:
e_i\in\{-n,\ldots,n\}\right\},\qquad
M_n=\left(\prod_{i=1}^n p_i\right)^n.
```

Take $`d`$ uniformly in $`\mathcal D_n`$, $`t`$ uniformly in $`[-M_n^2,M_n^2]`$ and $`a`$ uniformly in $`M_n^{-2}K`$, independently. Let $`\mathcal Q_n`$ average a function on pairs of input and chart over $`D_d T_{t,a}`$ with these choices.

For each fixed $`j`$ use the tests for $`n\ge j`$

```math
V_{j,n}(X)=\max_{J\in\mathscr T}
(\mathcal Q_n B_{n,n})(X,J). \tag{9}
```

This is one choice for the entire average. It is a finite maximum. Indeed the times used have $`|s|\le M_n^2+jM_n`$, and the finite positions lie in $`M_n^{-2}K`$ since $`d^{-1} A_n\subset M_n^{-2}K`$. The displacement in (6) after translation and dilation equals $`d(J(z_l)-J(z_i))`$. Since $`d M_n^2 K\subset L_n`$, one needs only the permutation of $`M_n^{-2}K/M_n^2K`$, an independent zero-fixing tree permutation at each of finitely many primes. All such level-preserving choices extend to full charts. The anchor also enters only modulo $`M_n^2 K`$. For the time integral one may cut into finitely many intervals at the box endpoints for the finitely many observed times. Thus the inputs use exact times, finitely many residue levels and the selection bits at the observed points. In particular an optimizing chart can be chosen measurably using fixed lifts for the finite choices.

## 3. The limiting optimum

We claim that

```math
\lim_{n\to\infty}\mathbb E V_{j,n}(X)
  =\max_{\nu\ \text{admissible}}\ \beta_j(\nu). \tag{10}
```

For each admissible law, integrating with its chart gives $`\mathbb E_\nu B_{n,n}`$ by invariance. Thus the left lower limit is at least each value on the right.

Conversely start with an optimizing chart per input and average this law using $`\mathcal Q_n`$. Call the result $`\nu_n`$. Its input marginal is always the starting law $`\mu`$. The measures are asymptotically invariant in total variation under each fixed affine change. Indeed composing on the left by $`D_q`$ multiplies the sampled $`d`$ by $`q`$, changing a vanishing fraction of the exponent box. Composing on the left by a translation adds $`(s/d,b/d)`$ to $`(t,a)`$ for fixed $`s,b`$. The real shift has magnitude at most $`|s|M_n`$ and the finite one belongs to $`M_n^{-2}K`$ for all large $`n`$. Moreover $`\nu_n`$ is exactly invariant under input translations by $`A_n`$ at time zero since $`d^{-1}A_n\subset M_n^{-2}K`$ for every sampled $`d`$.

Hence for fixed $`r\ge j`$ and $`n\ge r`$, (7) gives

```math
\mathbb E V_{j,n}
  = \mathbb E_{\nu_n} B_{n,n}
  \le \mathbb E_{\nu_n} B_{r,r}.
```

The right side is bounded uniformly in $`n`$ by the input second moment for a fixed box.

On a sequence attaining the upper limit extract a further subsequence converging on all products of $`L^1(\mu)`$ input tests with finite chart cylinder indicators. Indeed for the countably many such indicators take simultaneous weak star limits of the conditional means in the unit ball of $`L^\infty(\mu)`$, using separability of $`L^1(\mu)`$. Positivity and consistency on all the finite partitions hold simultaneously almost surely. The limits thus give a measurable probability kernel on the compact inverse limit and a joint law $`\nu`$. Invariance passes to the limit, since under each fixed action a chart cylinder has clopen preimage, hence a finite union of cylinders. Use bounded measurable input tests to check this passage. Thus $`\nu`$ is admissible. Each $`B_{r,r}`$ is a finite sum of the indicated integrable product tests. Pass to the limit first with $`r`$ fixed in the last bound and then let $`r\to\infty`$ using (8). This gives (10), including attainment.

Finally, if $`W`$ meets $`Y_*`$ with positive probability, in a countable maximizing family some single chart has a positive chance of detecting a member of $`W`$. Then §1 and (10) make at least one limiting optimum positive. The converse follows from §1 and maximality in Theorem 1. This proves Theorem 3.
