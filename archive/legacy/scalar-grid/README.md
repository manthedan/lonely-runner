# Residual Fourier sums on a single grid

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a list on one integral grid of length $`N^{1+o(1)}`$, the large divisor residuals admit a direct pointwise bound. The Euclidean norm over the divisors admits a cubic bound with arbitrarily small fixed loss. Away from a short list of actual Fourier peaks and rational returns of the grid step, the cubic bound gains a fixed power. The proof uses the component estimates in [Local](../filtered-winners/filter-local.md) and [Prime windows](../prime-window/README.md).

## 1. Statement

Use $`H\to\infty`$, write $`[X]=\lim\log_H X`$ after passage to subsequences and let $`\lesssim`$ absorb $`H^{o(1)}`$. All parameters and test functions are as in [Local §1](../filtered-winners/filter-local.md#1-statement), with the following specifications and changes.

* Replace its list and structural hypothesis by at most $`N`$ distinct labels

```math
v=a n,\qquad N h/2<n\le N h,\qquad
h=H^{o(1)},\qquad 1\le a\le H^{1+\tau+o(1)} \tag{1}
```

with $`a,n`$ integers. Both $`h`$ and its reciprocal may have subpower size. The physical height parameter of Local is $`ah`$. In particular $`F(t)=N^{-1}\sum_v f(v)\mathrm e(vt)`$ with $`|f|\lesssim1`$.
* In the main range take $`\tau=0`$, $`H^{3-o(1)}\le N\le H^{C_*}`$ and an ordinary prime interval as in Local, with limiting exponent $`\gamma`$ in a fixed compact subinterval of $`(0,\gamma_*)`$. In the shorter range take $`\tau=\tau_0`$ in a fixed compact subinterval of $`(0,.001)`$, $`3+2.99\tau_0\le [N]\le 2C_*`$, no prime weight and $`\gamma=0`$. Here $`C_*>4`$ is fixed. The upper bound $`\gamma_*`$ is sufficiently small. Allow the large divisor cutoff $`0<u<.01`$ in the main range and $`0<u<.02`$ in the shorter range.
* Take $`1\le Q\lesssim H`$, $`M=H/Q`$ and $`\mathcal E=\{1\}\cup[H^{1-u},C_1H]`$ restricted to integers. The set of prime choices consists of the retained primes in the main range and the single choice $`\pi=1`$ in the shorter range. As in Local put

```math
B_E(\theta)=H^{-1}\sum_\pi\sum_{[E,\pi]\mid m}
\psi(m/M) F(m\theta),\qquad R_E=B_E-Z_E.
```

In a divisibility condition or with two arguments $`[E,\pi]`$ denotes the least common multiple. For the central part $`Z_E`$ use the original common arcs

```math
\theta=c/q+v_0/(NH^2),\quad (c,q)=1,\quad
q\max(1,|v_0|)\le H^{2.05},\qquad
|v'|=\frac{ah|v_0|}{QH}\le H^\eta.
```

Keep the labels with $`q\mid [E,\pi]v`$ in each summand there, and use zero elsewhere. The strip exponent $`\eta>0`$ is sufficiently small, as in Local. All statements allow simultaneous phase reversal.

Fix any $`0<\zeta<.01`$. Put

```math
\begin{split}
\mathcal D_a(\zeta)=\{\theta:\ &\exists d\in\mathbb N,\
H^{1-\zeta/10}\le d\le H^{1+\zeta/10},\\
&\|d a\theta\|\le H^{\zeta/10}/N\}.
\end{split} \tag{2}
```

For measurable $`\vartheta_E(\theta)`$ with $`\sum_E|\vartheta_E|^2\lesssim1`$ write $`R=\sum_E\vartheta_E R_E`$ and $`c_\theta(m)=\sum_{E\mid m}\vartheta_E`$, using only $`E\in\mathcal E`$. Say that $`\theta`$ passes the small-value test if for each $`m`$ with $`\psi(m/M)c_\theta(m)\ne0`$ and some $`\pi\mid m`$ from the prime choices, every test of [Local (2)](../filtered-winners/filter-local.md#1-statement) at $`m\theta`$ is $`<H^{-\zeta}`$ in absolute value. Explicitly the tests are

```math
N^{-1}\sum_{ke\mid v} f(v)\mathrm e(v m\theta+\lambda v/k),
  \qquad \#\{v:ke\mid v\}\ge N H^{-\zeta},\qquad
\operatorname{den}(\lambda)\le H^\zeta.
```

Write $`\mathcal A`$ for the set passing these tests outside $`\mathcal D_a(\zeta)`$.

**Theorem.** With $`\mathcal I=NH^2\int_{\mathbb R/\mathbb Z}`$, one has

```math
\begin{aligned}
  \sup_{E,\theta}|R_E(\theta)|&\lesssim H^{-1+\gamma},\\
  \mathcal I\left(\left(\sum_E|R_E|^2\right)^{3/2}\right)
  &\lesssim H^{30\gamma+12\eta},\\
  \mathcal I(\mathbf1_{\mathcal A}|R|^3)&\ll H^{-c}
\end{aligned} \tag{3}
```

for some $`c>0`$. The last estimate holds also for the Euclidean norm in place of $`|R|`$ if one tests all $`m`$ in the indicated smooth and prime support. It suffices to use only $`k`$ divisible by $`a`$ in the tests.

Choose $`\gamma_*`$ sufficiently small after $`\zeta`$, then the compact prime range and sufficiently small positive real smoothing and strip exponents with $`\eta<\epsilon/20`$. In the shorter range only $`\zeta`$ and the compact range of $`\tau_0`$ are needed before these auxiliary exponents. For fixed other parameters the power $`c`$ works for all sufficiently small $`\eta>0`$. Implicit constants may depend on $`\eta`$. Thus in both ranges the loss in the second line can be made smaller than any prescribed fixed positive exponent.

## 2. Scalarization and the pointwise bound

Write $`\alpha=a\theta`$ modulo one. Form the scalar analogues of the sums for the labels $`n`$, using height parameter $`h`$ and variable $`\alpha`$. In particular the scalar central test uses denominator $`d`$ at $`\alpha=b/d+v_s/(NH^2)`$ and real variable $`h v_s/(QH)`$. A reduced original fraction $`c/q`$ maps to $`b/d`$ with $`d=q/(q,a)`$ and $`v_s=a v_0`$, preserving the real variable. At this fraction the condition $`q\mid [E,\pi]v`$ is exactly $`d\mid [E,\pi]n`$.

We first bound the difference of the two central parts in **sum of absolute values over $`E`$**. Every scalar fraction has exactly $`a`$ preimages with their denominators at most $`ad`$. Whenever $`Qd\le H^{1.02}`$ and $`|h v_s/(QH)|\le H^\eta`$, the scalar and every lifted arc pass both common cutoffs. Indeed

```math
d|v_s|\le H^{2.02+\eta+o(1)},\qquad
q|v_0|\le d|v_s|,\qquad q\le H^{2.02+\tau+o(1)}.
```

Consequently a difference can use only terms with $`Qd>H^{1.02}`$. For either set of arcs the scalar envelope [Local (4)](../filtered-winners/filter-local.md#2-envelopes-and-the-level-to-exclude) bounds the absolute sum by $`\lesssim b_d/Q`$ with $`b_d\lesssim h/d`$ and $`\sum_d b_d\lesssim1`$. Hence the supremum of the error is $`\lesssim H^{-1.02}`$. Its normalized square integral is $`\lesssim H^{1+\eta}/Q`$ as in Local (5). In the original variable count at most $`ad`$ lifted numerators with duration $`O(QH^{1+\eta}/(ah))`$ each in $`dv_0`$. In particular the error has cubic integral $`\lesssim H^{-.02+\eta}`$.

It remains to work on the scalar circle. The tests with original index $`ak`$ become the scalar tests with index $`k`$ and unchanged twisting parameter, divisibility threshold and multiplier. For any desired restriction on the preimages take a measurable preimage maximizing the scalar residual with its assigned coefficients among the available preimages, using zero coefficients if none are available. Haar measure under multiplication by $`a`$ bounds the integral over those preimages by the integral of the maximum. For the vector norm one may take maximizing coefficients pointwise by Euclidean duality.

We prove the first line of (3) on this circle. Fix $`E,\pi`$, set $`s=[E,\pi]`$, $`L=H/(Qs)`$, and fix any small $`\delta>0`$. Only $`L`$ bounded below by a fixed positive constant need be considered. If $`L\le H^\delta`$ the bound $`O(H^{-1+\delta+o(1)})`$ for this summand follows by absolute values. Otherwise Poisson summation bounds the kernel at each label $`n`$ by

```math
O_B\left(\frac{L}{H}(1+L\|s n\alpha\|)^{-B}\right)
```

for any fixed $`B`$. If at most $`N H^\delta/L`$ integers in the band (1) have $`L\|s n\alpha\|\le H^{\delta/10}`$, the same bound $`H^{-1+\delta+o(1)}`$ follows with any subset of labels removed.

In the remaining case use the lattice

```math
\left(\frac n{Nh},\frac{L}{H^{\delta/10}}(s n\alpha-r)\right),
  \qquad (n,r)\in\mathbb Z^2.
```

The points inside the unit square in supremum norm are collinear. Otherwise the second successive minimum is bounded and a reduced basis bounds the number by a constant times the reciprocal covolume $`Nh H^{\delta/10}/L`$, a contradiction. Write their primitive generator in the original integer coordinates as $`(q,z)`$ with $`q>0`$. Counting multiples in the band gives

```math
q\le L H^{-\delta+o(1)},\qquad
|s\alpha-z/q|\le H^{-.9\delta+o(1)}/(Nq).
```

Let $`b/d=z/(s q)`$ in lowest terms. Every contributing point in the square has $`q\mid n`$, equivalently $`d\mid sn`$. If $`|NhH(\alpha-b/d)/Q|\le H^\eta`$, this is a scalar common arc since $`d\le s q\le H/Q`$ and $`d|v_s|\le H^{2+\eta+o(1)}`$. The central subtraction removes all these points. Otherwise every point in the band on this line has $`L|s n\alpha-r|\gg H^\eta`$, giving arbitrary power decay. Every point outside the square with nearest integer $`r`$ also gives arbitrary power decay. Summing over the at most $`H^{\gamma+o(1)}`$ prime choices and letting $`\delta`$ decrease proves the first line.

## 3. The local level calculation

Use scalar notation from now on. The normalized measure on the scalar circle is again $`\mathcal I`$, and the tests use the labels $`n`$. Consider a level

```math
\delta=H^{-p_B+o(1)},\qquad
\mathcal I(\{|R|\ge\delta\})\gtrsim\delta^{-3}. \tag{4}
```

We allow additional measurable restrictions on the set in (4). The scalar square and supremum bounds [Local (5)](../filtered-winners/filter-local.md#2-envelopes-and-the-level-to-exclude) give $`z\le p_B\le1+\eta-z`$ for $`z=[Q]`$. We prove

```math
p_B\ge1-22\gamma-8\eta,\qquad
\text{the set in (4) cannot lie in }\mathcal A. \tag{5}
```

We first prove this conclusion for any of the three local assignments of [Local §3](../filtered-winners/filter-local.md#3-local-restrictions-and-the-small-real-offset) with its exact multiplier restriction allowed, on its assigned measure $`\gtrsim\delta^{-3}`$. Here and below that chapter uses $`v`$ for a scalar label, $`q`$ for a scalar denominator, $`v_0`$ for the scalar offset and $`v'=h v_0/(QH)`$. The bounds $`\mu_k\le\min(1,h/k)`$ and $`\sum_{k,e}\mu_{ke}\lesssim1`$ remain in force. The allowance $`h<1`$ only changes subpower factors since both $`h,h^{-1}`$ have subpower size. In particular the band stays in a fixed compact subinterval of the positive line after division by $`Nh`$.

### Constant conductor and small real offset

For a contributing term in this case, [Local (7)](../filtered-winners/filter-local.md#3-local-restrictions-and-the-small-real-offset) and its cubic calculation give

```math
\begin{gathered}
j=[Qd],\quad t=[h/k]=-[k],\quad v_*=-[\mu_k],\quad q=kd,\quad b\ge0,\\
j\ge1-b-\gamma-2\eta,\quad p_B\ge j+v_*+b/2,\quad
z+t+2v_*\le3\eta+\gamma-b/2.
\end{gathered}
```

Here $`b`$ is the exponent of the remaining multiplier divisor in that calculation. Since $`v_*\ge-t\ge0`$ we have $`z+v_*+b/2\le3\eta+\gamma`$. Therefore $`j\ge1-8\eta-3\gamma`$ and

```math
[q]=j-z-t\ge1-11\eta-4\gamma,\qquad
[q]+z\le p_B\le1+\eta.
```

The small real offset gives $`\|q\alpha\|\le q QH^{\eta-1}/(Nh)`$. Thus the original angle is in (2) for small enough $`\gamma_*,\eta`$ relative to $`\zeta`$, and the bound on $`j`$ gives (5).

### Other conductors

Use [Local §§4–5](../filtered-winners/filter-local.md#4-the-other-projections-with-frozen-coefficients), through its estimate (12). We recall the needed facts and the absence of a structural hypothesis at these steps. After separation into conductors $`r`$ the exact projection before choosing a large divisor $`E`$ has the form (8) there with multiplier $`m=(d/a')n'`$, $`q=kdr`$, $`a'\mid d`$ and $`(a',r)=1`$. We use $`a'`$ for the conductor parameter to distinguish it from the grid step, and $`n'`$ for the new multiplier index. Put

```math
\begin{gathered}
f=[a'],\quad T=h/k,\quad t=[T]\le0,\quad
L=Ha'/(Qd),\quad j=[Qd],\quad C=[rU],\qquad U\asymp\max(1,|v'|).
\end{gathered}
```

Use $`z_0`$ for the exponent of the number of selected triples $`(k,d,r)`$, $`\sigma`$ for that of the projected sample measure per triple, and put

```math
w=\min(z_0,j),\quad \xi_0=z_0-w,\quad e=j-w,\quad
l=1-w,\qquad p=p_B-w.
```

Then [Local (9)–(12)](../filtered-winners/filter-local.md#5-selecting-a-shortened-operator) give

```math
\sigma=3p+t-\xi_0-l-e,\qquad
p\ge e,\qquad p-\omega\le1-j-b. \tag{6}
```

Here $`b`$ is now the exponent of $`B_0=E/(E,d/a')`$ chosen after the simultaneous squared norm estimate. The nonnegative overlap cost $`\omega`$ may be taken to be zero. To check this, the overlap case would require $`p-\omega\ge.49`$. If $`E>1`$, its divisibility $`E\mid B_0d/a'`$ gives $`b+j-f-z\ge1-u`$, contrary to (6) since $`u<.02`$. If $`E=1`$, use the unmodified overlap exclusion in [Local §5](../filtered-winners/filter-local.md#5-selecting-a-shortened-operator), from [Projected §§4–6](../prime-window/projected.md#4-a-preliminary-restriction-when-the-samples-overlap) and [Signed §4](../prime-window/signed.md#4-overlap). The hypotheses there at the outer limit are $`t\le1`$, $`[N]\ge3`$, $`1-p_B\ge0`$ and vanishing costs for real smoothing, denominator slack and prime exponents. They hold here as in Local, with $`t\le0`$ and $`p_B\le1+\eta`$. The parameters are chosen in the same order. For the shorter range the slack can be taken small using the sufficiently small upper bound on $`\tau_0`$ of Local. These steps use the input moments and conductor operators before any progression exclusion.

Consequently $`p\le1-j-b\le l`$ and $`\sigma\le2p`$. At the selected triple the input has normalized squared norm $`\mathcal P\lesssim H^{-\xi_0}`$ and some operator with fixed coefficients satisfies

```math
\int_{\mathrm{selected}}|G_{B_0}|^2
\gtrsim \frac{T}{L/B_0}H^{p+f-\xi_0} \tag{7}
```

by Local (11). One may dyadically select a level contributing to (7) with measure exponent $`\sigma'\le\sigma`$. The integral sums over the unit residues and integrates in $`dv'`$. The operator has length $`L/B_0`$, an input permuted by a unit and either smooth coefficients or a remaining ordinary prime interval with the stated omissions. This accounts also for primes dividing $`B_0`$.

Use the coarse version of [Operator (1)](../prime-window/operator.md#1-individual-estimates) at cost at most $`H^{\gamma+o(1)}`$, and [Operator (5)](../prime-window/operator.md#3-a-character-estimate), on this shortened operator. Both allow the smooth case at zero exponent cost. Exact conductor holds, with $`r=1`$ used only on the high real band. We get

```math
p+f-\gamma\le C/3,\qquad
p+f-\gamma\le
\begin{cases}
  \sigma',& \sigma'\le0,\\
  \max(0,(3\sigma'-C)/4),& \sigma'>0.
\end{cases} \tag{8}
```

For the angular bound use a maximal separated set on the selected level at unit spacing in $`v'`$ per residue, retaining the required sample count up to constants. For nonpositive measure exponent bound by one point times the measure. The first bound in (8) uses the full integral. In particular $`\sigma\ge-\gamma`$. If $`p+f>\gamma`$ then

```math
4(p+f-\gamma)\le 3\sigma-C
  \le 6p-3(p+f-\gamma),
```

so $`p+7f\le7\gamma`$. Thus in all cases

```math
p+f\le7\gamma,\qquad
l=3p+t-\xi_0-e-\sigma\le22\gamma,\qquad
p_B=1-l+p\ge1-22\gamma. \tag{9}
```

Return to the **whole** projected operator of Local (8), before (7) and the choice of $`E`$. Its magnitude at the original sample is at least $`H^{e-p-o(1)}`$. There are $`O(L)`$ terms, each with subpower multiplier coefficient and the normalization $`1/L`$. Hence some contributing term has projected Fourier magnitude at least $`H^{e-p-o(1)}`$. Its actual multiplier $`m`$ is in the original smooth and prime support with $`c_\theta(m)\ne0`$. The exact conductor expansion [Projected rows (4)](../filtered-winners/projected-rows.md#3-the-short-actual-angle-witness) works at any multiplier length. For the removed divisor $`t_1\mid r`$ each term has weight at most $`1/\varphi(t_1)`$ and rational correction denominator dividing $`a't_1`$. Expand the remaining coprimality by divisors $`e'`$. There are only subpower many terms. In a term witnessing the required magnitude,

```math
t_1\le H^{p-e+o(1)},\qquad
\operatorname{den}(\lambda)\le H^{f+p-e+o(1)},\qquad
\mu_{ke'}\ge H^{e-p-o(1)},\qquad
|F_{k,e',\lambda}(m\alpha)|\ge H^{e-p-o(1)}.
```

Here $`F_{k,e',\lambda}`$ denotes the scalar version of the tests in §1. The smoothing error is negligible as in Local. The real phase is unchanged and the rational phase is exactly the original one plus the displayed twist. The bound (9) contradicts the small-value test for $`\gamma_*`$ sufficiently small. This proves (5) for the local assignments.

## 4. Global levels

First work in the shorter range. Suppose (4) holds and violates (5). The argument of [Local §8](../filtered-winners/filter-local.md#8-the-level-assertion-outside-the-many-prime-case) applies with the following details.

* If the central envelope at the level of (4) is present on the required measure, this gives local case 3, already treated. Otherwise retain the level on a subset where the envelope is negligible by a fixed power, and dyadically select an actual $`|B|`$ level at least comparable to $`\delta`$, writing $`B=\sum_E\vartheta_E B_E`$. Its exponent is no larger than the original $`p_B`$ and now at most $`1-z`$ by the square bound on $`B`$. The resulting level still violates (5).
* The low assignments and the two passes of Local §8 use the unmodified multiplier level and the exact divisor level at the respective stages. On the complement of low assignments the changed central terms are bounded by

```math
\lesssim \sqrt{h P^{4\epsilon} H^\eta/N}
```

within the low eligibility cutoff, where $`P=H^{1+\tau}`$. Outside that cutoff use $`\lesssim H^{-2-\tau+\eta}`$ as in Local. Both are negligible relative to the current level since $`h=H^{o(1)}`$. Unmodified centers reaching the level would be on a common arc with the excluded envelope.
* Use [Ordinary rows §§1–4](../filtered-winners/ordinary-rows.md#1-using-actual-values) at fourth moment gain zero, in either pass. At the exceptional graph endpoint there, if $`p_B<1`$, even one of the selected left copies would force $`h\ge H^{1-p_B-o(1)}`$ by [its §3](../filtered-winners/ordinary-rows.md#3-obtaining-low-multiplicity), impossible. Indeed this copy would give that many distinct multipliers at the subpower inner level, with only subpower multiplicity per right bin and only $`h H^{o(1)}`$ available bins. If $`p_B=1`$ the violation of (5) requires all small values. The actual inner level then has exponent of decay at least $`\zeta`$ by the untwisted test on the entire scalar list, or by the size bound if the list is below threshold. This excludes the exceptional graph endpoint by [its §4](../filtered-winners/ordinary-rows.md#4-where-this-changes-the-original-paths). The remaining assignments are local cases 2 and 3 as in Local §8, a contradiction.

The same proof applies in the main range until the last two steps, where Local §8 requires $`1-p_B\ge\gamma^2`$. When $`1-p_B<\gamma^2`$ the numerical bound in (5) already holds. A violation requires the small-value restriction outside (2). Use [Local §9](../filtered-winners/filter-local.md#9-many-primes-and-the-single-prime-alternative). Its many-prime assignments are local case 3 with permitted slack. In the single-prime alternative put $`X=H/D`$ and use the shorter result with $`\tau_0=\gamma/(1-\gamma)`$, $`\eta'<\eta/2`$ and $`\zeta'=\zeta/2`$. The new nontrivial divisors $`J=E/(E,\pi)`$ are at least $`X^{1-u'}`$ for some $`u'<.02`$, and their coefficients still have squared sum at most subpower. The scalar height parameter is still $`h`$. As in Local §9, every shorter center lifts to a center bounded by the excluded envelope after restoring its factor $`1/D`$, and some shorter residual is $`\gtrsim D\delta`$ at angle $`\pi\alpha`$. For each retained preimage the shorter actual multiplier $`n'`$ has coefficient $`c_\theta(\pi n')`$, so the original small-value requirement implies the shorter one. A shorter exceptional return at $`d'`$ would give the original return at $`d=\pi d'`$ since

```math
d' = X^{1\pm\zeta/20}\quad\Longrightarrow\quad
H^{1-\zeta/10}\le\pi d'\le H^{1+\zeta/10},
  \qquad X^{\zeta/20}\le H^{\zeta/10}
```

for large $`H`$, using the interval convention for $`\pm`$. Thus the entire shorter observation lies outside its exceptional set.

Choose a prime retaining a fraction $`\gtrsim1/D`$ of the level. Multiplication by $`\pi`$ preserves Haar measure on preimages, so the image has at least the ordinary measure of the retained set. Choose one available preimage measurably at each such point. Its shorter normalized measure times $`(D\delta)^3`$ is at least a subpower fraction of the original normalized measure times $`\delta^3`$, since $`X^2D^3/(D H^2)=1`$. This contradicts shorter (5), proving (5) globally.

For the second line of (3), take maximizing coefficients and split into dyadic levels. A level below $`H^{-1+22\gamma+8\eta}`$ in magnitude contributes at most $`H^{22\gamma+9\eta+o(1)}`$ by the square estimate. More generally every level with (4) satisfies this bound by (5). Only $`O(\log H)`$ levels need be kept since the normalized measure grows at most polynomially. Thus a fixed larger limiting exponent would contradict (5). The same selection on $`\mathcal A`$ proves the power saving, since failure of every power saving gives (4) on a subsequence. Returning through §2 proves (3).

For clarity about dependence on the strip width, the same contradiction works for every sufficiently slowly decreasing $`\eta\to0`$. If a uniform saving failed, choose successive fixed positive strip widths decreasing to zero with failure at powers tending to zero. At each width choose the scale sufficiently large to realize the indicated level and the subpower losses of all the component estimates. In particular, on the high real band at conductor one the Poisson errors are smaller than any prescribed inverse power by taking enough derivatives at that fixed width. The shorter width in the prime alternative can be chosen separately at each stage. In this diagonal selection one can impose the estimates at the first successively many fixed path lengths, since each is an eventual estimate. All exponent comparisons above persist with limiting $`\eta=0`$, including the strict margins for the small-value and exceptional tests. The remaining path and overlap arguments have the same limits as in Local. This gives the asserted uniformity.

## 5. Finite checks

Run [the checker](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

It checks the change of denominators in the central subtraction, the lift of the single-prime coefficients, the rational twist under exact conductor projection and the exponent inequalities used for the two local cases. These finite checks concern the identities and comparisons in the proof.
