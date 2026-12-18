# Recovering the core moments at an arbitrary return scale

[Main results and proof index](README.md)

## 1. Preparation

Use the setting of [the main theorem](README.md#1-three-directions) with $`k=2`$ or $`3`$ distinct directions, each core nonempty. Here assume that all speeds are at most $`N^C`$ for a fixed $`C`$. Each core $`U_i`$ satisfies

```math
v r_i\in\mathbb Z,\qquad |v(\theta-r_i)|\le 1/(NX)
  \qquad(v\in U_i),\qquad X\to\infty.
```

Other speeds may also meet these conditions. Take $`\theta`$ in $`[0,1)`$ by subtracting the same integer from it and the rationals. Decrease $`X`$ if needed so $`X=N^{o(1)}`$, preserving the cores. This only adds near speeds to the desired conclusion.

Use [the two-direction preparation](../period-many/pair.md#1-preparing-the-groups) for all $`k`$ directions. Assign a speed $`v`$ its unique rational $`r`$, if any, with

```math
\operatorname{den}(vr)\le N^{1/10},\qquad |v(\theta-r)|\le N^{-9/10}.
```

The spacing of rationals at the tested denominators gives uniqueness. Choose $`P_0\to\infty`$ sufficiently slowly and an integer $`J`$ between $`X^{1/2}/2`$ and $`X^{3/4}`$ with $`P_0J<X`$ so that, after deleting $`o(N)`$ speeds, every assignment satisfies

```math
|v(\theta-r)|\le1/(NP_0J)
  \quad\text{or}\quad |v(\theta-r)|>P_0/(NJ). \tag{12}
```

Indeed we can use arbitrarily many disjoint gaps from $`J=\lfloor X^{1/2}P_0^{4a}\rfloor`$ for positive integers $`a`$. Call the first case grouped. All the core speeds are grouped on their prescribed directions.

Let $`B_i^*`$ be the largest speed grouped on $`r_i`$ and $`s_i=\operatorname{den}(r_i)`$. The $`s_i`$ are polynomially bounded, and

```math
\operatorname{lcm}(s_i,s_j)\ge NP_0J\min(B_i^*,B_j^*)/2
  \qquad(i\ne j) \tag{13}
```

by comparing the two bounds on $`|r_i-r_j|`$. Use

```math
D_i(v)=\max(\operatorname{den}(vr_i),v/B_i^*).
```

As in the cited preparation choose $`R=N^\eta`$, $`Q_0=N^{\eta^2}`$ with $`\eta\downarrow0`$ so slowly that $`Q_0`$ dominates $`P_0,\log N`$ and divisor counts on each fixed polynomial range. Delete $`o(N)`$ further speeds to arrange that every $`D_i(v)`$ is at most $`Q_0`$ or greater than $`R`$. This uses disjoint bands from successive exponents related by squaring and averaging the total number of violations across the $`k`$ directions.

On the remaining list define

```math
W_i=\{v:D_i(v)\le Q_0\},\qquad T_i=W_i\setminus U_i,\qquad
V_0=V\setminus\bigcup_i W_i.
```

The largest grouped speeds used in (13) remain the reference bounds. No core speed has been deleted. Indeed $`D_i(v)\le1`$ there and $`D_i(v),D_j(v)\le R`$ together are impossible, since they imply

```math
\operatorname{lcm}(s_i,s_j)\le v D_i(v)D_j(v)
  \le R^3\min(B_i^*,B_j^*).
```

This also gives disjointness of the $`W_i`$. Each $`W_i`$ meets the desired conclusion on near speeds, since

```math
|vr_i-\operatorname{round}(v\theta)|
  \le Q_0/(NP_0J)+1/(NX)<1/Q_0
```

there and the denominator is at most $`Q_0`$.

## 2. The counts

Within each indicated list separately, keep the widest interval at each actual center. Use $`C_i,R_i,Z`$ for the resulting counts on $`U_i,W_i,V_0`$, respectively. Thus $`R_i\ge C_i`$ pointwise. In particular the event that the core misses and the expanded list hits has indicator at most $`R_i-C_i`$ even if the retained speed at some center changes.

The [mixed moment estimates](../three-directions/triple.md) apply by (13) and the two gaps. Use them on every choice of $`U_i`$ or $`W_i`$ separately. This gives (6) of [the probabilistic lemma](groups.md#1-a-probabilistic-lemma) for $`k=3`$, as well as all identities there involving only two groups and $`Z`$ for $`k=2`$. One can supply an empty third group with reference speed one and a distinct prime denominator between $`N^{C+3}`$ and $`2N^{C+3}`$ in the latter case. In particular

```math
\mathbb E_N[C_i(C_i-1)]\le (2|U_i|/N)^2,\qquad
\mathbb E_N[R_i(R_i-1)]\le (2|W_i|/N)^2.
```

All counts have bounded second moment. We will also use

```math
\mathbb E_N Z+\sum_i\mathbb E_N(R_i-C_i)
  \le M\Big(V\setminus\bigcup_iU_i\Big)+o(1).
\tag{14}
```

Indeed $`R_i-C_i`$ is at most the count retained within $`T_i`$. The sum of separate retained lengths over $`T_1,\ldots,T_k,V_0`$ differs from that on their union by at most the total intersection length at coincident centers across different lists. This is $`o(1)`$ by [the shared-center estimate (9)](../three-directions/triple.md#2-cost-of-shared-centers). The deletions do not increase the right side.

## 3. A comparison on the joint core miss

Let $`F`$ indicate the simultaneous miss of all cores on the original circle. Write $`F_u(t)=F(t)F(t+u)`$. Let $`Z_u(t)`$ count retained intervals of $`V_0`$ containing both $`t`$ and $`t+u`$ with a common real lift of their center. We claim, uniformly for $`u\ge0`$,

```math
\int F_u Z_u=\int F_u\int Z_u+o(1). \tag{15}
```

We extend [the two-core comparison](../period-many/pair.md#3-a-comparison-on-the-two-core-misses) using the [strip estimate (6)](../fixed-tests/planes.md#1-the-estimate).

At $`z=t+u/2`$ the outside phase radii are $`(1-Nvu/2)_+/N`$ with the same winning masks. In particular $`u>2/N`$ contributes zero. Round each positive numerator of the radius up to a mesh $`b\in\{1/L,2/L,\ldots,1\}`$ and replace the resulting radius by $`1/N_b`$ for $`N_b=\lfloor N/b\rfloor`$. This costs $`O(1/L)+O_L(1/N)`$ in total integrated error. Work with each of these finitely many outside sublists at fixed $`L`$.

Use $`z=t'+(x+m)\theta`$ with $`t',x`$ independent uniform on $`[0,1)`$ and $`m`$ an independent uniform integer in $`[0,J)`$. Replace the core phases at the two times by $`v(t'+xr_i\pm u/2)`$. The total measure error is $`O(J/X)=o(1)`$ by interval differences. It remains negligible against the outside count by Cauchy and the second moment bound. The resulting test has the form

```math
\prod_i G_i(s_i t'+s_i r_i x)
```

with bounded factors of polynomial total variation, since $`s_i\mid v`$ on $`U_i`$ and each core has polynomially many endpoints. The primitive phases for any two distinct indices are independent uniform, by their nonzero determinant. In particular the pair identity for $`B_i=\mathbf1_{\{C_i=0\}}`$ in (7) follows by the same replacement at zero on just those two indices. For three factors we retain the actual product test.

Average the outside count over $`m`$. By the cyclic step in [the cited comparison](../period-many/pair.md#3-a-comparison-on-the-two-core-misses) this gives a constant plus full projections onto the grouped directions, up to $`o(1)`$ in $`L^1(t',x)`$. Here are the parameters. At fixed $`L`$ the assignment with bounds $`N_b^{1/20},N_b^{-1+1/20}`$ is contained in the initial assignment. On the grouped rows there of order $`q=\operatorname{den}(vr)\le P_0`$, replace the shift by $`(x+m)r`$ at total cost $`O(1/P_0)`$ by (12). At a projected center the cyclic mask has mean-square averaging error at most $`\delta_J`$ times its mean with $`\delta_J\to0`$ uniformly by [cyclic averaging (4)](../period-two/cyclic.md#1-a-projected-center). The expected number of active projected centers is at most $`2P_0`$, so Cauchy gives integrated error $`O(\sqrt{P_0\delta_J})=o(1)`$ by choosing $`P_0`$ slowly enough. On the remaining labels use [the cyclic lemma](../period-two/cyclic.md) at $`N_b`$ with $`Y=\sqrt{P_0}`$. Any order at most $`Y`$ within $`Y/(N_b J)`$ would be assigned, grouped and split off, and (12) gives the required gap since $`N_b/N`$ is bounded. All these masks are inherited from the original $`V_0`$.

For a projection onto $`r_i`$ every contributing outside row has $`q>R`$ since it is grouped and $`v\le B_i^*`$. The probability that a uniform integer is divisible by some such $`q`$ is at most $`\tau(s_i)/R=o(1)`$ since each $`q`$ divides $`s_i`$. Thus [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) replaces that projection by its mean with negligible error.

On a different grouped direction $`r=r_0/s`$ reduced, write $`v/s=a/q`$ in lowest terms and $`y=st'+r_0x`$. As in [the projected-count formula](../fixed-tests/application.md#3-projected-counts-on-the-distinguished-lines) a single projected row contributes

```math
\frac1q\sum_{n\in\mathbb Z}
\omega_v(\gcd(a,n))\mathbf1_{\{|ay-n|\le q/N_b\}}
```

for $`0\le\omega_v\le1`$. This is $`2/N_b`$ times the masked strip with covector $`a(s,r_0)`$ and length $`2q/N_b`$. All heights are polynomial since $`s\mid vq`$, and equal covectors determine the positive first coordinate $`vq`$, hence have multiplicity at most $`N^{o(1)}`$ by the divisor bound. None is parallel to any core direction. The strip estimate therefore replaces their sum against the product test by the sum of the means. This proves (15) upon sending $`L\to\infty`$. All estimates apply to any sequence of displacements, giving the stated uniformity. At $`u=0`$ this is precisely the second identity in (7).

## 4. The upper endpoint

Suppose the cores together have at most $`N/2`$ speeds and

```math
\mathbb E_N Z\longrightarrow1,\qquad
\sum_i\mathbb E_N(R_i-C_i)\longrightarrow0.
```

On $`F=1`$ there is an actual hit from $`V_0`$ up to probability $`o(1)`$, by almost coverage and the second limit. Thus the list formed by the cores and $`V_0`$ already almost covers. At each actual center shared by a core and $`V_0`$, a change to the common widest choice costs $`o(1)`$ in total by the shared-center bound of Section 2. In particular the winning mass of $`V_0`$ in the combined list is $`1+o(1)`$.

Apply [the comparison for retained intervals (11)](../projection-cuts/turnover.md#1-a-comparison) to this combined list with ordinary core miss $`F`$. Indeed the common-hit event for its retained outside intervals is bounded by $`Z_u`$. The mean of $`Z_u`$ is the retained mass on $`V_0`$ alone minus its weighted change sum $`\sum_v\alpha_v\min(vu,2/N)`$, with $`\alpha_v`$ the retained fraction of centers on $`v`$. Changing to the combined choice alters the mean by $`o(1)`$ uniformly, by the same shared-center bound. Thus (15) gives the required upper bound. The comparison forces more than $`.51N`$ core speeds, a contradiction.
