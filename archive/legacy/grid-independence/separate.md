# Separating marked grids

[Main results and proof index](README.md)

## 1. Phases and observations

Use a fixed finite list of positive integral steps $`g_i=g_{i,N}`$ and arbitrary real phases $`\alpha_i=\alpha_{i,N}`$. Observe the lattices

```math
M_N(g_i t+\alpha_i)(j,n)
  =\big(j/N,N((g_i t+\alpha_i)j+n)\big)
```

at time $`t`$ uniform modulo $`N!`$. For each pair write $`a=g_i/\gcd(g_i,g_j)`$ and $`b=g_j/\gcd(g_i,g_j)`$. Require

```math
\max(a,b)+N^2\|l(b\alpha_i-a\alpha_j)\|\to\infty
  \quad(l=1,2,\ldots). \tag{1}
```

Here $`\|\cdot\|`$ means distance to the integers. This includes arbitrarily phased grids with escaping reduced ratios, and permits repeated steps when the corresponding phase differences escape every fixed rational at scale $`N^{-2}`$.

Retain every fixed principal level in the ordinary observations. In any local frame chart we may further observe arbitrary bounded marks of the original horizontal index of each specified column. The functions defining the marks may vary with $`N`$.

**Theorem.** Under (1) the marked systems in different grids are mutually independent in every joint limit. More precisely, for any chart tests $`F_{i,N}`$ as in [Rational shifts §1](rational.md#1-the-limits),

```math
\mathbb E_t\prod_i F_{i,N}(g_i t+\alpha_i)
  -\prod_i\mathbb E_\theta F_{i,N}(\theta)\to0. \tag{2}
```

In particular arbitrary hit and avoidance events on fixed bounded horizontal windows are allowed. The number of marked columns and the number of grids can be any fixed integers.

We first establish two ingredients. The proof of (2) is completed by [entropy under shifts](entropy-shifts.md).

## 2. The structured case

When all marks are bounded-complexity nilsequences, (2) follows as in [Rational shifts §2](rational.md#2-structured-marks). We specify the ordinary projection in this setting. Use the [shifted argument](../grid-lines/jitter.md#2-a-shifted-pair-of-systems) with the different steps and initial phases. The one-factor arguments are unchanged by the phase, each orbit still has the same marginal, and the time-one action is still integral in each orbit frame. Between any two factors a graph in the tail Lie algebra forces the horizontal and vertical scalars $`D,c`$ of the intertwiner to be nonzero rationals of bounded height with $`D/c=g_i/g_j`$. In particular $`a,b`$ stay bounded. The remaining lower triangular entry is bounded, so the argument on the horizontal generator $`(1/N,N(g_i t_N+\alpha_i))`$ forces

```math
\|l_0(c\alpha_i-D\alpha_j)\|\ll N^{-2}
```

for a fixed positive integer $`l_0`$, using $`c g_i=D g_j`$. Clear the bounded denominator of $`l_0 c/b`$ and pass to a constant numerator on a subsequence. This contradicts (1). Thus the ordinary Lie algebra is full. In the nilpotent extension, transport of the fixed polynomial uses $`(j/N,N(g_i t_N+\alpha_i)j)`$, and the rest of that proof applies without change. In particular the ordinary observations alone have product Haar law.

We will also use the following consequence in a *single* grid. Let $`m`$ be a fixed common period and $`F_N`$ a fixed structured chart test. For each prime $`p\nmid m`$ with $`p\nmid g_i`$ eventually, take the phase shifts $`g_i m s/p`$, $`0\le s<p`$. Then

```math
\lim_{p\to\infty}\limsup_N
  \left\|\frac1p\sum_{s=0}^{p-1}F_N(\theta+g_i m s/p)
  -\mathbb E_\theta F_N\right\|_2=0. \tag{3}
```

The residues of $`g_i`$ just permute the sum. Expand the square. Diagonal pairs cost $`O(1/p)`$ and distinct pairs are covered by the structured case of rational mixing since their differences have denominator $`p`$. For products of such tests on several active grids we can also use (3) jointly. At fixed $`p`$, after fixing the step residues there, the second moment is computed on the product of the limiting one-grid systems by the structured case of (2). Indeed within a grid a fixed rational shift reads the original marks at rational columns, as detailed below. The resulting products of single-grid pair averages tend to the required value by the same off-diagonal estimate. This use requires only the structured case.

## 3. Conditional independence on one grid

For the rest of this chapter fix one grid and write $`\theta`$ for its uniform phase. Consider a finite collection of one-bounded horizontal marks needed at indices in $`[-CN,CN]`$. For the proof of (2), take each to be an indicator, using finite simple approximations. Combine marks on the same line at any fixed chart into one function of the original horizontal index at its primitive representative. This is legitimate since all multiples are fixed in the chart. Increase $`C`$ as necessary for those representatives.

Extend each function $`f_N`$ periodically from its window, setting unused positions to zero, using a common prime period $`P_N\in[10CN,20CN]`$ with $`C\ge1`$. Take the approximations $`g_{N,a}`$ of [Rational shifts §3](rational.md#3-a-common-approximation), real and in $`[0,1]`$ by projection to this interval in the energy minimization. Use nested complexity classes covering the cyclic nilsequences of **every** fixed degree. Then the same minimization gives

```math
\begin{aligned}
  \lim_{a\to\infty}\limsup_N\|f_N-g_{N,a}\|_{U^k}&=0
  &&\text{for every fixed }k\ge2,\\
  \lim_{A\to\infty}\sup_{a,b\ge A}\limsup_N
  \|g_{N,a}-g_{N,b}\|_2&=0.
\end{aligned} \tag{4}
```

For the first line use the real part of the rotated correlating sequence in that proof.

In a joint limit record the ordinary observation and all these approximating marks at all nonzero rational columns in local frames. Let $`\mathcal Z_i`$ be the sigma field they generate in this grid. Record the original indicators there too, separately. At a column with nonintegral original horizontal index give the marks value zero. Integrality is a fixed congruence on the frame. Countably many observations suffice by using a countable atlas with null boundaries, all fixed principal levels and compact exhaustion. Joint limits exist after extraction by tightness of ordinary observations and compactness of the data in each chart. At any fixed nonzero rational column in a compact chart, each approximating sequence converges in the limiting $`L^2`$ as $`a\to\infty`$, by the second line of (4). In fact the first moment estimate in [Rational shifts §3](rational.md#3-a-common-approximation) still applies with the fixed denominator as an extra factor since the original vertical index is now in a fixed fractional lattice. The indices range over a fixed multiple of $`[-P_N,P_N]`$, so boundedly many periods suffice. Write $`X`$ for the original limiting indicator there and $`G`$ for the limit of the approximations.

**Lemma.** We have $`\mathbb E[X\mid\mathcal Z_i]=G`$. At finitely many pairwise nonparallel rational columns in one chart the indicators are mutually independent given $`\mathcal Z_i`$. These statements hold also at $`\mathcal Z_i`$-measurably chosen columns in the countable atlas, with the same nonparallel requirement.

To prove the lemma, test the product of the indicators against continuous chart weights, fixed residues and finitely many fixed approximating marks, allowing products and conjugates. Such tests suffice by bounded approximation. All columns can be read in a common chart, partitioning by the frame changes on overlaps. It suffices to replace the indicators by their approximations one at a time, at cost tending to zero as $`a\to\infty`$ after taking the limit in $`N`$. Other positions of the product can be arbitrary one-bounded functions in this replacement.

Use the coprime frame sum of [Rational shifts §4](rational.md#4-exact-summation-for-fixed-shifts) with the corresponding rational linear forms in the top row of the frame. Impose horizontal integrality and other fixed residues first, treating the nonintegral convention separately. After truncating coprimality and approximating the weights we are on the cyclic square of prime size $`P_N`$ with a character weight. If the compact frame range is larger than the central period, first partition the continuous weight smoothly into finitely many patches of side less than $`P_N/2`$ in integer coordinates, and use cyclic coordinates centered at each patch. This is possible since $`P_N\asymp N`$. The marks on integral inputs are periodic. Evaluating each rational form modulo $`P_N`$ agrees with its integral value there, also across period changes, and the residue weights on each patch admit the same trigonometric approximation.

The distinguished residual is now $`(f_N-g_{N,a})(L)`$ on the cyclic square for one nonzero form $`L`$. All other factors on nonparallel forms can be combined by direction. Absorb the character weight using two further independent directions avoiding the existing ones. The fixed approximating factors on forms parallel to $`L`$ give one bounded-complexity cyclic nilsequence $`\Psi(L)`$, since scalar substitutions modulo the prime preserve this class. Its complexity is fixed independently of $`a`$. It suffices to show the corresponding average tends to zero.

Use the [cube approximation (3)](../nil/residues.md#2-testing-by-a-polynomial-orbit) on $`\Psi`$ at $`L`$ with $`r`$ independent uniform cyclic increments $`h_1,\ldots,h_r`$, where $`r`$ exceeds its filtration degree. The coset map is periodic by the [cyclic inverse theorem conventions](../nil/inputs.md#2-cyclic-groups), so there is no cost at the edges of the period. At any fixed accuracy this expresses $`\Psi(L)`$ up to that error as a sum of products of bounded factors on

```math
L+\omega\cdot h,\qquad 0\ne\omega\in\{0,1\}^r,
```

with bounded total absolute coefficient. These forms, $`L`$ and all remaining directions are pairwise nonparallel in the enlarged space. The [linear forms inequality](../nil/mixing.md#2-approximation-of-the-bounded-factors) and the first line of (4) prove the desired cancellation. Let the weight errors and the prime truncation error go to zero. This proves the replacement and hence the lemma, including the measurable choices by partitioning.

## 4. Reading the shifts

At a fixed rational phase shift $`u`$ the shifted frame and all its original residues are determined from the ordinary observation at sufficiently divisible levels. Indeed write $`U_u=\left(\begin{smallmatrix}1&0\\u&1\end{smallmatrix}\right)`$, so $`M_N(\theta+u)=M_N(\theta)U_u`$. If the source frame is $`Y=M_N(\theta)\gamma`$, the shifted lattice is $`Y\gamma^{-1}U_u\mathbb Z^2`$. The rational lattice in these frame coordinates is determined by $`\gamma`$ modulo $`\operatorname{den}(u)^2`$, by conjugating the congruence kernel by $`U_u`$. A rational column $`c`$ in source frame coordinates belongs to the shifted lattice precisely when $`U_{-u}\gamma c`$ is integral, with this expression giving all its shifted original residues. Its horizontal index is unchanged. Thus marks in the shifted frame are read at rational source columns. This applies to rational columns of the shifted frame too, and the reverse shift gives the inverse operation.

All these readings are valid in the joint limit. For fixed shifts use compact charts first, on which only finitely many frame changes are needed, and exhaust the ordinary law. Chart boundaries are null also in the shifted law by phase invariance. A simultaneous rational shift of time acts in each grid by its corresponding rational phase shift after fixing the residues of the steps. For observations of any fixed level use a sufficiently divisible common period before reducing the shift. By extraction the step residues can be assumed stable at every fixed modulus. In particular the whole finite family of translated ordinary and marked observations has the original one-time law at each translate. The conditional means $`G`$ at shifted positions are still the limits of their horizontal approximations there.
