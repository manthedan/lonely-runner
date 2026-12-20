# Small individual terms and recombination

[Main results and proof index](README.md)

## 1. The individual estimate

We verify the changes to [Cut Harmonics, Individual Cutoffs](../cut-harmonics/cutoffs.md#1-a-simultaneous-estimate). Take any role with (5), suppressing its index. For $`B\subseteq V`$ set

```math
F_B(t)=N^{-1}\sum_{v\in B}c_v e(vt),\qquad
F_B^+=F_B-T_{\xi_B}(F_B),\qquad
T_\xi(z)=z\vartheta(H^{2\xi}|z|^2)
```

where $`\vartheta`$ is real smooth between zero and one, equal to one up to $`1/4`$ and zero from one onwards. Take arbitrarily small fixed $`\tau>0`$. There is a partition $`\mathcal B`$ into at most $`H^\tau`$ parts with $`0<\xi_B<\tau`$ taking at most two fixed values, such that for every sufficiently small fixed $`\gamma`$ and $`0<\eta<\gamma/20`$,

```math
P(t)=\sum_k\psi(k/M)\sum_{B\in\mathcal B}F_B^+(kt),\qquad
\Pr\{|R-P|\ge H^{-c}\}\ll H^{-c}D/N \tag{16}
```

for some fixed $`c>0`$, where $`M=M_i\asymp_*D`$. The partition and thresholds are independent of the weights, tests and divisor $`d`$ in (6). We will also use the separate estimates in §4 below.

In the proof we always choose $`\gamma`$ before $`\eta`$. For a sublist we keep the subtraction defined by the full-list denominators in [Centers §2](centers.md#2-the-subtraction). A selected center will therefore be used on the sublist even when it carries very little of that sublist. A center omitted on the full list is small on every sublist in absolute envelope. The assignment estimates already allow this convention.

## 2. A list excluding translated progressions

For a list with no $`N H^{-\lambda}`$ labels on any translated arithmetic progression of length at most $`N H^\lambda`$, $`\lambda>0`$ fixed, use that list as a single part. First suppose $`D\ge H^\gamma`$.

The proof of [Assigned Peaks, Corollary 4](../assigned-peaks/deletion.md#1-statement) applies with the following changes. If the full residual $`R`$ is $`\gtrsim1`$ on a set of assignment ratio (12) at least $`\gtrsim1`$, [Assignments §2](assignments.md#2-assigning-a-residual) gives the excluded progression. By a diagonal choice the set where $`|R|\ge H^{-a}`$ thus has ratio $`\lesssim H^{-a}`$ for some fixed $`a>0`$. The set where $`P`$ may be nonzero also has ratio saving a power, for every sufficiently small fixed $`\xi_B>0`$ by [Assignments §1](assignments.md#1-a-single-multiplier). Its allowed upper exponent can be chosen independently of the positive lower bound on $`[M]`$.

If (16) fails with $`c\downarrow0`$, the set where $`|R-P|\gtrsim1`$ therefore has measure at least $`\gtrsim D/N`$ yet has assignment ratio saving a power. We can retain this measure with $`|G-P|\gtrsim1`$. Indeed the selected arc overlaps cost $`o(D/N)`$ with a power saving. Elsewhere $`|Z|\gtrsim1`$ requires the arcs with $`\nu_q\gtrsim1/D`$, $`q\lesssim hD`$ and offsets $`\lesssim1/(Y M)`$, of cost $`\lesssim D/N`$. These are covered by a family in (12) with $`\sum qU\lesssim K`$, using $`K=hM^2`$ and $`X=YM`$ as there.

Thus the [sampling argument](../assigned-peaks/deletion.md#3-sampling-the-remaining-multipliers) applies. Take a sign and a common dyadic band of the individual tapered terms contributing to $`G-P`$. Its magnitude scale $`1/\ell`$ satisfies $`H^{\xi_B}\lesssim\ell\lesssim M`$. On retained measure $`\gtrsim M/N`$, at least $`\gtrsim\ell`$ multipliers per point have $`|F_B(kt)|\gtrsim1/\ell`$ since the taper never increases the magnitude. The ratio still saves a power, so [the sampling lemma](../assigned-peaks/sampling.md) gives $`\asymp_*K`$ rows of spacing $`\gtrsim1/X`$ with a power saving in the discrete ratio. Indeed $`K`$ grows by a power and $`X,K`$ are polynomial. All the required image points lie in $`\lesssim h\ell^2`$ bins of width comparable to $`1/Y`$ by Parseval on the sum and its derivative.

This contradicts the graph bound. For $`[h],[M]\le\sigma`$ use [Active Lifts Theorem 1](../active-lifts/README.md#1-results), reflecting the rows for a negative sign. Otherwise $`[h]>0`$, and [Branch Parity Lemma 3](../branch-parity/README.md#2-graph-form) with $`n=4,5,6`$ gives respectively the other three rows of our table. Its last height bound is $`20/17>1`$. The graph requires only the displayed parameters and the discrete ratio just obtained.

This proves (16) in this case when $`D\ge H^\gamma`$. For $`D<H^\gamma`$ there is no subtraction and the trivial bound $`\lesssim D H^{-\xi_B}`$ suffices once $`\gamma<\xi_B/4`$.

## 3. A translated progression

For $`B\subset b+g[-L,L]`$ with $`b\in B`$, $`L\lesssim N`$, $`g\lesssim h`$ and $`(b,g)\le h H^{-\kappa/3}`$, we use the estimate of [Slice Peaks, Theorem 1](../slice-peaks/README.md#2-results) for

```math
\sum_k\psi(k/M)T_\xi(F_B(kt)).
```

When $`[M]`$ is bounded below by a fixed positive constant and $`\xi`$ is a sufficiently small fixed positive number, its magnitude exceeds $`H^{-a}`$ on measure at most $`H^{-a}D/N`$, for some $`a>0`$. The upper bound on the permitted $`\xi`$ can be chosen independently of this lower bound on $`[M]`$, as in [Cut Harmonics, Individual Cutoffs §2](../cut-harmonics/cutoffs.md#2-dependence-on-the-lower-multiplier-exponent).

Here are the checks for large $`h`$ and the changed subtraction.

* At the projected variable $`s=gt`$, the sum on indices $`x`$ with $`v=b+gx`$ has frequencies bounded by $`N h_0`$ with $`1\le h_0\lesssim1`$. Thus [the sampling proof](../slice-peaks/sampling.md#1-a-projected-assignment) uses the graph bound only with $`[h_0]=0`$, $`[M]\le\alpha<\sigma`$. This includes the proof with a projected density in $`[0,1]`$.
* The [square estimate](../slice-peaks/square.md) when $`QU\le M H^{1/10}`$ uses $`M^2 H^{1/5}/N`$ small by a power for separation. Its final two alternatives use $`g/(g,b)`$ or $`h/g`$ large by a power, and the divisor bound for $`g`$. No upper bound on $`h M/N`$ is used. Subpower enlargements in the multiplier scale and the constants in the derivative estimates are harmless in these power comparisons.

* In [the diagonal proof for larger $`QU`$](../slice-peaks/sampling.md#2-an-upper-bound-on-the-denominators-times-the-width), the individual peak pullback is at $`h_0`$. For the return to the original role one needs a square saving in $`Z_B`$. For the sublist mass $`\nu'_q`$ we have $`q\nu'_q\lesssim (b,g)+q/N`$, since $`\gcd(q,g)\mid b`$ for every nonempty contribution. Also $`q\le h D H^\eta`$ for every selected denominator. Thus $`q\nu'_q`$ saves a power against $`h`$ and (8) gives the square saving including the unequal centers. One can use any auxiliary subtraction with sufficiently small positive width exponent on this diagonal when $`[M]>0`$.
* Lifting the assignments at $`s`$ gives the same restriction on $`t`$ as there since $`g`$ is polynomial. On a restriction retaining $`\gtrsim M/N`$ measure, only subpower factors are removed in reducing $`gq`$ to lowest terms, by averaging all branches for each projected point. The new denominator and offset sizes are $`\asymp_*gQ`$ and $`\asymp_*Uh/g`$ respectively, the latter at resolution $`Y M`$. Thus (13) holds, and (14) forces $`QU\lesssim M`$. This contradicts $`QU>M H^{1/10}`$. If the exponent of $`M`$ tends to zero on the diagonal, the original bound $`QU\lesssim M^2`$ already contradicts this inequality.

This proves the required individual estimate on the translated pieces.

## 4. The partition and the two square estimates

Take $`0<\xi_1<\tau`$ sufficiently small for §3, then use $`D\ge H^{\xi_1/4}`$ there. By the diagonal argument of [Cut Harmonics, Individual Cutoffs §3](../cut-harmonics/cutoffs.md#3-the-partition), for some fixed $`\lambda_0,a>0`$ that estimate still holds with saving $`a`$ for

```math
L\le N H^{\lambda_0},\qquad
g\le 2h H^{\lambda_0},\qquad (b,g)\le h H^{-\kappa/2}.
```

Indeed a sequence violating the estimate with $`\lambda_0,a\downarrow0`$ would meet the hypotheses of §3. For smaller $`D`$ use the pointwise bound $`\lesssim D H^{-\xi_1}`$.

Take $`\lambda>0`$ sufficiently small compared with $`\lambda_0,a,\xi_1,\kappa,\tau`$. Successively remove pieces of at least $`N H^{-\lambda}`$ labels on translated progressions of length at most $`N H^\lambda`$, taking a label of that piece as $`b`$. The number of labels and the interval size give $`g\le 2h H^\lambda`$, and (5) gives $`(b,g)\le h H^{-\kappa/2}`$. For each piece take $`\xi_B=\xi_1`$. On every selected denominator

```math
q\nu'_q\lesssim H^\lambda(b,g)+q/N
  \lesssim h H^{-\kappa/3},
```

so (8) gives a central square saving of $`H^{-\kappa/3}`$. Use Chebyshev and sum over the at most $`H^\lambda`$ pieces. On the union of these pieces, denoted by subscript $`s`$, the estimate (16) holds with exponent $`c_s>0`$ fixed before $`\lambda`$ is chosen. We can take $`c_s`$ less than one hundredth of $`\min(a,\xi_1,\kappa)`$ and $`\lambda<c_s/10`$.

The final remainder, denoted by subscript $`f`$, has the translated progression exclusion at exponent $`\lambda`$. Use §2 to choose $`\xi_2\in(0,\tau)`$ for this piece and finally $`\gamma,\eta`$ sufficiently small. This proves (16) with a possibly smaller saving $`c_f`$ on this portion. The empty portion contributes zero. In the three roles we use the same parameters, decreasing the savings as needed. Hence (16) holds also for the full list.

By [the two square costs](../cut-harmonics/cutoffs.md#4-two-different-square-costs),

```math
\int |P_f|^2\lesssim D/N,\qquad
\int |P_s|^2\lesssim H^\lambda D/N. \tag{17}
```

In fact, for a single part the squared norm is $`\lesssim D|B|/N^2`$, using $`|F_B^+|\le|F_B|`$ and the divisor bound for nonzero frequencies. The constant coefficient costs at most $`\lesssim D^2 H^{2\tau}|B|^2/N^4`$ by the taper threshold, sufficient since $`D H^{2\tau}\le N`$. The polynomial frequency truncation in that proof uses only a polynomial first derivative, which still holds. Apply Cauchy over the translated pieces. The two portions of the residual separately have the square bound (8).

## 5. Recombination

We give the conclusion to emphasize that it uses [one exceptional set](../cut-harmonics/recombine.md#1-a-common-exceptional-set) for all divisors in (6). Use [the paired peak theorem](../paired-peaks/README.md#1-event-theorem) with a fixed sufficiently small positive exponent $`\omega`$ satisfying $`N^\omega\le H^{1/5}`$, at multiplier bound $`\asymp_* H`$ covering all original supports. We take $`\tau`$ sufficiently small for the following assertion, before all other cutoff choices. Except on a set of measure $`\ll H^{-c}H/N`$ with fixed $`c>0`$, any three multipliers $`m_i`$ with $`\psi_i(m_i/U_i)\ne0`$ and some $`F_{B_i}^+(m_i t)\ne0`$ in each role satisfy

```math
(m_1,m_2,m_3)> T. \tag{18}
```

Indeed a nonzero term requires $`|F_{B_i}(m_i t)|>H^{-\tau}/2`$. Taking $`\tau`$ small permits both the paired estimate at this threshold and the union over all pairs of parts, including both signs. Off the exceptional pairs, all pairwise reduced heights are at most $`N^\omega`$. Thus $`|m_1|/(m_1,m_2,m_3)\le N^{2\omega}`$ by taking a least common multiple.

Include in the same set $`E`$ all exceptional sets of (16) in the two separate forms, using $`dt`$ as the angle there for each $`d`$ in (6). We retain $`|E|\ll H^{-c}H/N`$ with possibly smaller fixed $`c`$ by $`\sum_d D\lesssim H`$. We can take a union of polynomially many intervals. Indeed between the polynomially many endpoints of (7) all the functions tested have polynomial derivative bounds. Use sufficiently short polynomial meshes and halve the thresholds in the upper bounds, decreasing exponents if needed.

In the remaining sum of (6) use $`R_1R_2R_3`$ at angle $`dt`$. Off $`E`$ replace each $`R_{i,f}`$ by $`P_{i,f}`$, and only then replace the $`s`$ portions. By (8), (16) and (17) the integral of the error for each $`d`$ is

```math
\lesssim(H^{-c_f}+H^{\lambda-c_s})D/N.
```

The normalized sum of errors saves a power. Pointwise on this same complement we have

```math
\sum_d\frac{\alpha_d}{d}\frac N D\prod_i P_i(dt)
  =\frac N H \sum_{m:\ (m_1,m_2,m_3)\le T}
\prod_i\left(\psi_i(m_i/U_i)
\sum_{B\in\mathcal B_i} F_B^+(m_i t)\right)=0.
```

Indeed $`m_i=d k_i`$ gives exactly these arguments with the original cutoffs, which are independent of $`d`$. Use the divisor identity in [Centers §1](centers.md#1-a-positive-count) and then (18).

On $`E`$ estimate the original product of residuals. Use (11) above level $`H^b`$ with $`0<b<c/10`$. For a dyadic band $`D_1\le d<2D_1`$ put $`m=H/D_1`$ and

```math
\mathcal E(u)=\frac1{D_1}\sum_{D_1\le d<2D_1}
  \frac1d\sum_{j\bmod d}1_E((u+j)/d).
```

Then $`\int\mathcal E^2\lesssim |E|/D_1+N^{-10}\lesssim H^{-c}m/N`$. Indeed $`D_1|E|\lesssim H^2/N`$ saves a power. At nonzero frequencies $`l`$ use Cauchy over $`d`$ on $`\widehat{1_E}(dl)`$, followed by the divisor bound on $`dl`$ through a sufficiently large polynomial cutoff. Larger frequencies cost at most $`N^{-10}`$ by the interval bound on $`E`$.

The normalized absolute cost on $`E`$ below level $`H^b`$ in this band is therefore

```math
\lesssim H^{2b}\frac N m\int \mathcal E(u)\sup_d |R_1(u)|\,du
  \lesssim H^{2b-c/2}.
```

The first inequality uses the projection of $`1_E`$ under $`t\mapsto dt`$ and $`|\alpha_d|\lesssim1`$. The second uses (9) and Cauchy. Summing the bands gives a power saving on $`E`$ as well. Together with the terms handled in [Centers §3](centers.md#3-terms-with-two-central-positions) and [Assignments §3](assignments.md#3-one-central-position), this contradicts $`\mathcal I\gtrsim1`$ and proves Theorem 1.
