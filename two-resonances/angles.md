# Two nearby rationals with shared credit

[Main results and proof index](README.md)

## 1. A dichotomy at arbitrary scales

Use $`p_N(V)`$ and $`M_V(E)`$ from [the main theorem](README.md#1-statement). For $`S\subseteq V`$ use the [shared credit rule](../weighted-returns/README.md#1-which-centers-count). At each center $`z`$ with winner $`v`$ charge the full length $`2/(Nv)`$ unless a speed $`w\in S`$ with $`wz`$ integral satisfies $`w\le bv`$. Write $`C_b(V,S)`$ for the sum of the charges.

There are absolute $`\delta_0,\lambda_0>0`$ with this property. Fix $`b\ge1`$. Let $`V`$ almost cover, let $`\theta\in\mathbb R`$ and suppose $`0\le\rho\le1/(NX)`$ for any $`X\to\infty`$. For at most two distinct rationals $`r_i`$ put

```math
U_i=\{v\in V: v r_i\in\mathbb Z,\ |v(\theta-r_i)|\le\rho\},
  \qquad U=\bigcup_i U_i.
```

Suppose

```math
C_b(V,U)\le 1+\delta_0. \tag{10}
```

Then one can split the indices $`N`$ into two sets with the following conclusions on each, ignoring finite sets.

* On the first there are almost-covering $`W\subseteq V`$ and a choice of $`i`$ with

```math
C_b(W,W\cap U_i)\le1+2\delta_0,\qquad
v r_i=\operatorname{round}(v\theta)
  \quad(v\in W,\ \|v\theta\|\le\rho). \tag{11}
```

* On the second there are $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ whose union contains speeds of $`V\setminus U`$ with total winning length at least $`\lambda_0`$ in $`V`$. These speeds can be required to satisfy

```math
\max\{v/\max U_i,\operatorname{den}(v r_i)\}
  \ge N^{1/(2\log\log\log N)} \tag{12}
```

for every $`i`$ with $`U_i`$ nonempty, where $`\operatorname{den}`$ denotes reduced denominator.

To prove this, take $`\delta_0`$ less than half the constant $`\delta`$ of the main theorem and less than one quarter of an absolute $`\tau>0`$ such that any almost cover has winning length at least $`1+\tau`$ eventually. Such $`\tau`$ exists by [the occupancy bound](../uniform-turnover/README.md#3-the-number-of-occupied-intervals). We also take $`2\delta_0`$ below the allowance in [simultaneous restrictions by shared credit](../weighted-returns/README.md#3-simultaneous-restrictions).

Use the [height reduction](../weighted-returns/normalization.md#1-the-reduced-list) with parameter $`\exp((\log\log N)^4)`$, obtaining $`V'`$ with $`cV'\subseteq V`$ and the [height bounds (5)](comparison.md#1-setup). Multiply $`\theta,r_i`$ by $`c`$ and take $`U_i'=(U_i\cap cV')/c`$. The defining tests still hold, and

```math
C_b(V',\textstyle\bigcup U_i')\le1+\delta_0+o(1).
```

Keep every index with original $`U_i`$ nonempty, even if $`U_i'`$ is empty. At least one $`U_i'`$ is nonempty for large $`N`$ by the occupancy bound. The $`U_i'`$ are disjoint since $`\rho<1/2`$.

Use $`s_i=\operatorname{den}(c r_i)`$ and $`B_i=(\max U_i)/c`$ in (A). If there are two groups,

```math
\operatorname{lcm}(s_1,s_2)^{-1}
  \le |c r_1-c r_2|\le2\rho/\min(B_1,B_2).
```

Choose $`\eta\to0`$ with $`\eta\ge1/\log\log\log N`$ such that only $`o(N)`$ labels have $`N^{\eta^2}<D_i(v)\le N^\eta`$ for some $`i`$. Indeed one can use arbitrarily many disjoint exponent bands obtained by successive squaring, starting at an exponent tending to zero sufficiently slowly. Discard those labels. The remaining groups $`W_i=\{v:D_i(v)\le N^{\eta^2}\}`$ contain the respective cores. They are disjoint by [the spacing argument](README.md#2-preserving-the-groups-under-height-reduction), and the remaining labels $`E`$ satisfy (A). For a single group simply use the single size and denominator test. One may adjoin an empty group, for example with $`B=1`$ and $`s`$ a prime larger than $`N^2\max V'`$.

Here is the accounting for this partition. Use the [shared-center estimate](../three-credit/mixed.md#2-shared-centers) between $`W_i`$ and its complement among nondiscarded labels. It uses only (5), the upper bound on $`D_i`$ and the lower bound outside, with (A) giving the latter on the other group. For two speeds $`v,w`$ the total overlap at equal centers is $`2\gcd(v,w)/(N\max(v,w))`$. Thus the sum of all such overlaps across parts is $`o(1)`$. At a center won in $`V'`$ by $`v\in E`$, credit from $`w\in U_i'`$ costs at most $`b`$ times this overlap there. Therefore

```math
M_{V'}(E)\le1+\delta_0+o(1).
```

The same argument for a winner in $`W_i`$ bounds credit coming only from the other core. If a new speed wins after passing to $`W_i`$ its interval is contained in the old winning interval at that center. Its length is thus charged to an overlap across parts or to a discarded label. The latter contribute $`o(1)`$ in total. Hence

```math
C_b(W_i,U_i')\le 1+\delta_0+o(1).
```

If a group $`W_i`$ is large enough for part 1 of [the main theorem](README.md#1-statement), take $`W=cW_i`$, which almost covers. Its internal election and charge are preserved by multiplication. For $`v=cw\in W`$ with $`\|v\theta\|\le\rho`$, the distance from $`v r_i`$ to $`\operatorname{round}(v\theta)`$ is at most $`(1+N^{\eta^2})\rho< N^{-\eta^2}`$, and $`v r_i`$ has denominator at most $`N^{\eta^2}`$. This proves (11).

Otherwise part 2 of that theorem gives (B) in $`E`$. Multiplication by $`c`$ gives the desired grids and loses $`o(1)`$ from the total mass in the original election. Take $`\lambda_0=\lambda/2`$. Since $`B_i`$ used the original maxima, $`D_i(w)`$ for $`w\in E`$ is exactly the left side of (12) for $`v=cw`$. This proves (12), including at indices where $`U_i'`$ was empty.

## 2. A uniform grid corollary

Fix $`\epsilon>0`$. Assume that for a given list $`V`$ no union of at most $`N^\epsilon`$ grids of length $`N^{1+\epsilon}`$ captures original winning length $`\lambda_0`$ or more. Take $`\mathcal R_\rho`$ to be the set of $`\theta`$ with (10) for some at most two rationals. Let $`m=\lfloor .51N\rfloor+1`$, $`B`$ the $`m`$-th smallest speed, and $`g`$ the largest integer dividing at least $`m`$ speeds. For all sufficiently large $`N`$ with $`p_N(V)\le\eta`$, these ranks exist and

```math
\mathcal N_{\rho/(D B)}
\big((g/\gcd(g,D))^{-1}\mathbb Z\big)
\subseteq \mathcal R_\rho
\subseteq \mathcal N_{K\rho/B}
\big((K g)^{-1}\mathbb Z\big)
  \qquad(0\le \rho\le c_0/N). \tag{13}
```

Here $`\mathcal N_h`$ is the closed radius $`h`$ neighborhood. The integers $`D,K\ge1`$ and $`\eta,c_0>0`$ can depend on $`b,\epsilon`$. For $`\theta\in\mathcal R_\rho`$ the unique nearest point of the last grid belongs to every witnessing set of rationals and has $`M(U_i)\ge\tau/(2b)`$ for the corresponding $`i`$, using $`M(U_i)=M_{U_i}(U_i)`$.

Indeed, [the usual lower inclusion](../uniform-turnover/grid.md#3-the-reverse-inclusion) uses a single rational and at least $`m`$ speeds, leaving charge less than one. The ranks exist for sufficiently small $`\eta`$ by [the common-start theorem](../torus-lines/README.md#the-direction-that-almost-covers), and $`B/g>N/50`$ by counting multiples at most $`B`$.

If the upper conclusions fail, take counterexamples with $`K=j!`$, $`\eta=c_0=1/j`$ and $`N>K^2`$ tending to infinity. Use witnessing rationals that violate the claim about witnesses if that is the point of failure. The second alternative of §1 cannot occur for infinitely many indices by the grid assumption. Apply (11) and the occupancy bound to get

```math
b M(U_i)\ge b M(W\cap U_i)\ge M(W)-C_b(W,W\cap U_i)\ge\tau/2
```

eventually. The speed cutoff and divisibility tests in [simultaneous restrictions by shared credit](../weighted-returns/README.md#3-simultaneous-restrictions) hold on $`W`$ for the size bound $`\max U_i`$ and divisor $`s=\operatorname{den}(r_i)`$, since their successes contain $`W\cap U_i`$. Thus with $`L_j=\lfloor\sqrt j\rfloor!`$, at least $`m`$ speeds of $`W`$ are at most $`j\max U_i`$ and multiples of $`s/\gcd(s,L_j)`$ eventually. It follows that

```math
B|\theta-r_i|\le j\rho,\qquad s\mid L_j Q,
```

where $`Q`$ is the lcm of all integers dividing at least $`m`$ speeds of $`V`$. By [the uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios), $`Q/g`$ is a bounded integer. Thus $`s\mid K g`$ eventually and $`K\rho/B<1/(2K g)`$ by the size of $`N`$. This proves uniqueness at the required point and gives the contradiction.

For example, the grid assumption holds when $`\mathbb E X_V^3\le N^{1-\xi}`$ for some fixed $`\xi>0`$, taking $`0<\epsilon<\xi/4`$. Otherwise one of the grids would contain at least $`(\lambda_0/2)N^{1-\epsilon}`$ speeds, giving $`\mathbb E X_V^3\gg N^{1-4\epsilon}`$ as in the main theorem. The finite-size conclusion in (13) is conditional on the grid assumption. No such assumption is needed for the dichotomy in §1.
