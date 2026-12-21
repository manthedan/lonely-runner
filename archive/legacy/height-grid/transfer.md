# From an approximate return to one rational direction

[Main results and proof index](README.md)

Use either setting of [the main results](README.md#1-results) and the same allowance $`b`$. Suppose $`p_N(V)\to0`$. Let $`U=\max V\le N^C`$ and $`F=\max(2,U/N^2)`$. Assume

```math
\begin{gathered}
X\to\infty,\qquad X=N^{o(1)},\qquad
\log\log(3F)=o(\log X),\\
\#\{v\in V:\|v\theta\|>1/(NX)\}\le bN.
\end{gathered} \tag{1}
```

Call speeds passing the tolerance near. We prove that there is a rational $`r`$ and a sublist $`W\subseteq V`$ with

```math
p_N(W)\to0,\qquad
vr=\operatorname{round}(v\theta)
  \quad\text{for every near }v\in W. \tag{2}
```

In the second setting use [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) first, passing to a sublist still almost covering for which

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
  \qquad\text{for every fixed } L>0.
```

In both settings, if all near labels have the same ratio $`\operatorname{round}(v\theta)/v`$, (2) holds already. Otherwise fix two near speeds $`t_i`$ with distinct ratios. We may use the original height bound $`U`$ even after restrictions.

## 1. Two gaps and the multiplier

For each speed record the rational $`a/d`$ in lowest terms with

```math
d\le N^{1/10},\qquad |v\theta-a/d|\le N^{-1+1/10},
```

if present. It is unique. Choose $`A,Y\to\infty`$ with

```math
\log\log(3F)=o(\log A),\quad
\log A=o(\log Y),\quad \log Y=o(\log X)
```

so only $`o(N)`$ recorded denominators lie in $`(A,Y^2]`$. Indeed put $`L_0=1+\log\log(3F)`$ and take integers $`J\to\infty`$ so slowly that $`(2J)^{J+2} L_0\le\log X`$. Use $`\log A=(2J)^i L_0`$, $`\log Y=J\log A`$ for $`1\le i\le J`$ and choose the least populated of the disjoint ranges. Remove these labels.

Use the [multiplier choice](../period-grid/transfer.md#1-three-classes-of-speeds) with $`L=\log A`$, $`R=\log L`$, $`P=L e^{-\sqrt R}/R^3`$. Choose $`T\in[R^3,2R^3]`$ by averaging, so only $`o(N)`$ denominators $`d\le A`$ have

```math
T<\max_{p<P}\nu_p(d)\log p\le T+6R.
```

Remove these labels too. Set

```math
D=\prod_{p<P}p^{\lfloor T/\log p\rfloor}=A^{o(1)},
  \qquad \vartheta=D\theta.
```

The denominators $`q_v=d/\gcd(d,D)`$ from surviving $`d\le A`$ are at most $`A`$. Each containing a prime below $`P`$ has a power of such a prime exceeding $`L^6`$. Moreover by the [prime reciprocal estimate](../fixed-height/fibers.md#1-exposing-a-divisor),

```math
\sup_{h\le A}\sum_{p\mid h,\ p\ge P}1/p=o(1). \tag{3}
```

All other recorded denominators yield $`q_v>Y`$.

Assign each speed its rational $`r_v`$ satisfying

```math
\operatorname{den}(v r_v)\le N^{1/16},\qquad
|v(\vartheta-r_v)|\le N^{-1+1/16},
```

if present. Dividing $`v r_v`$ by $`D`$ gives exactly the original recorded rational, by uniqueness and the slack in both thresholds. In particular $`\operatorname{den}(v r_v)=q_v`$ in the notation above.

Choose $`H`$ among integers $`\lfloor X^{1/2}Y^{6j}\rfloor`$, $`j\ge1`$ with $`H\le X^{3/4}`$. The number of choices tends to infinity. Since the windows

```math
1/(NHY^2)<|v(\vartheta-r_v)|\le Y^2/(NH)
```

are disjoint, choose $`H`$ so only $`o(N)`$ assigned speeds lie in the window. Delete them. All deletions together cost $`o(1)`$ in covered measure.

Call the assigned speeds with $`q_v\le A`$ and error at most $`1/(NHY^2)`$ resonant. Those among them with $`q_v=1`$ form the core. Call all nonresonant speeds far. Every near label survives these deletions and belongs to the core with $`v r_v=D\operatorname{round}(v\theta)`$ since $`DHY^2\le X`$ eventually.

Every subset of the far speeds satisfies [the far estimate (2)](far.md#1-the-estimate) for all $`N\le N'=O(N)`$. Indeed both distinct rational directions required in [Centers (1)](centers.md#1-a-strip-of-primitive-vectors) persist for $`\vartheta`$, using $`D\operatorname{round}(t_i\theta)/t_i`$. The assignments at $`(N')^{1/20}`$ are among those just made. The error gap with factor $`Y^2`$ implies the required gap with $`Y`$ even at $`N'`$. In the smaller-error case all remaining far denominators exceed $`Y`$.

## 2. The projected tests

Apply [the projected center argument](../period-grid/transfer.md#2-projected-centers). We verify the changes of parameters here. Use uniform $`t`$ on the circle and an independent uniform integer $`m'\in[0,H)`$. At time $`t+m'\vartheta`$ replace the resonant phases by

```math
vt+m' v r_v=vt+m'a_v/q_v.
```

Translation of the intervals costs $`O(1/Y^2)`$ in total probability, a bound also valid for the narrower tests below. The core now uses just $`t`$.

At projected center $`z=j/(q_v v)`$ a resonant hit requires $`|t-z|\le1/(Nv)`$ and one congruence $`m'a_v\equiv-j\bmod q_v`$. Outside a set of $`t`$ of measure $`o(1)`$, all active rows at any such center have the same $`r_v`$. Indeed if two such rationals differ then

```math
\gcd(q_v v,q_w w)\le q_v q_w(v+w)/(NHY^2)
```

by spacing. This gcd counts the shared centers modulo one. With radius at most $`1/(N\max(v,w))`$ for simultaneous activity, the total exceptional measure is $`O(A^2/(HY^2))`$.

Consequently at each active center the congruences are compatible, by (6) in the cited argument. Split the resonant outsiders into two groups according as all prime divisors of $`q_v`$ are at least $`P`$, or some prime divisor is smaller. Use the same sums $`c_z(t)`$ of $`1/q_v`$ over active rows, and call a center heavy in a group if that group's sum exceeds a fixed $`\lambda>0`$.

* For the second group every heavy hit requires a prescribed residue of $`m'`$ modulo a prime power exceeding $`L^6`$ of a prime below $`P`$. The union at any one such center has conditional probability $`O(P(L^{-6}+1/H))=o(1)`$ by compatibility and the least such power at each prime. This suffices since the integral of the number of heavy centers is at most $`2/\lambda`$. There are no resonant denominators larger than $`A`$.
* On avoiding the heavy tests of the first group, [the conditional congruence estimate (8)](../period-grid/transfer.md#3-conditioning-and-the-far-speeds) applies for all moduli at most $`A`$ by (3), when restricting to a fixed bounded number of heavy centers as there. For light hits, [the clipped profile estimate (7)](../period-grid/transfer.md#2-projected-centers) holds on each group. Indeed the projected radii agree across the reduced numerators of each denominator and $`q_v\le A=o(N)`$.
* For the far speeds the [weighted interval sieve](../period-grid/sieve.md#2-prescribed-residues-and-far-counts) applies because $`\log A=o(\log Y)`$. Its proof requires the bound on rational frequencies up to $`A^{F_0}`$ for any fixed $`F_0`$, supplied by §1. The same proof applies to each fixed contraction of the far intervals, including arbitrary subsets with the least speed retained at each actual center within the subset. For a contraction $`c\in(0,1]`$, enlarge the radius to $`1/N'`$ with $`N'=\lfloor N/c\rfloor`$.

## 3. Recovering the core

These checks give the hypotheses used for (4) and (6) of [the argument with narrowed intervals](../period-grid/sparse.md#1-the-core-and-the-avoided-tests). To make explicit how we apply them, let $`F_0(t)`$ be the event of a core miss, $`\pi_N`$ its measure, $`W_0`$ the remaining outside labels and $`\beta=2|W_0|/N\le2b`$. Suppose $`\pi_N`$ stays bounded below on a subsequence. For the event $`\mathcal A`$ imposing $`F_0`$ and the heavy avoidances of that argument, with integrated heavy weight $`h_*\in[0,\beta]`$, we obtain

```math
\begin{aligned}
  \Pr(\mathcal A)&\ge \pi_N e^{-h_*/\pi_N}-o(1),\\
  \Pr(\mathcal A,\ \text{an outside hit})
  &\le(\beta-h_*)\Pr(\mathcal A)+o(1).
\end{aligned}
```

Thus $`h_*\le\beta-1+o(1)`$ by almost coverage. For $`0\le u\le4/N`$ put $`\mathcal A_u=\mathcal A\cap F_0(t+u)`$ and $`S(u)=\sum_{v\in W_0}\min(vu,2/N)`$. Then, uniformly in $`u`$,

```math
\Pr(\mathcal A_u,\ \text{a common outside interval at }
t+m'\vartheta,\ t+m'\vartheta+u)
  \le(\beta-S(u))\Pr(\mathcal A_u)+o(1).
```

For this use of (6), the resonant congruences stay unchanged, with the same heavy and light classification at $`t`$. The common interval test for $`v`$ at the midpoint has radius $`(1-Nvu/2)_+/N`$ in phase. As in [the narrowing argument](../period-grid/sparse.md#2-narrowing-the-far-intervals), round the positive contraction factors for far labels upward on a fixed mesh. Apply §2 on each resulting subset at the midpoint. The errors are uniform because §1 holds for every sequence of these subsets. The mesh and heavy threshold can then decrease sufficiently slowly, exactly as for (4) and (6) there.

In the general setting these estimates contradict [the uniform comparison](../uniform-turnover/grid.md#1-transfer-to-a-single-line). Indeed the core has at most $`(1/2+o(1))N`$ speeds since $`\beta\ge1-o(1)`$. Thus its missed measure has the required absolute lower bound and $`\Pr(\mathcal A)\ge\pi_N-2\kappa-o(1)`$ as there. In the second setting the pruned pair bound permits [the seventeen-time comparison](../period-grid/sparse.md#3-seventeen-times) with $`\beta\le1.00046`$, again giving a contradiction.

Therefore the core almost covers. For its rows the integer forms $`vt+(v r_v)x`$ on the two-torus almost cover as well, since replacing $`v(t+\vartheta x)`$ by this form for $`0\le x<1`$ costs $`O(1/(HY^2))`$ in total measure. The [common-start theorem](../torus-lines/README.md#the-direction-that-almost-covers) gives one direction alone still almost covering. Dividing its slope by $`D`$ proves (2) as in [the integer lift](../period-grid/transfer.md#4-the-integer-lift).
