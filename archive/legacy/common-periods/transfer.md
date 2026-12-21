# Transferring approximate periods

[Main results and proof index](README.md)

## 1. The common step

Let $`V\subset[1,N^C]`$ be an almost cover of at most $`N`$ distinct positive integers, with $`C`$ fixed. Fix $`\epsilon>0`$ and $`0<\sigma<1`$. Write $`R=\log\log N`$. Let $`1<X\le N`$ satisfy

```math
\Omega=\frac{\log X}{R^3\log R}\longrightarrow\infty.
```

Suppose

```math
\#\{v\in V:\|v\theta\|>1/(NX)\}\le(1/2-\epsilon)N. \tag{1}
```

For $`T`$ tending to infinity set

```math
L_T=\log T,\quad R_T=\log L_T,\quad
P_T=L_T\exp(-\sqrt{R_T})/R_T^3.
```

Use $`J_s=\lceil R_X^{3/2}\rceil`$ and

```math
M_X=\prod_{p<P_X}p^{\lfloor 2R_X^3/\log p\rfloor},\qquad
E_X=\prod_{p<P_X}p^{\lfloor 2R_X^3/(J_s\log p)\rfloor}. \tag{2}
```

These products are over primes and $`E_X^{J_s}\mid M_X=X^{o(1)}`$. Our goal for the given range of $`X`$ is to show that the set

```math
U=\{v\in V:\|v E_X\theta\|\le 1/(N X^{1-\sigma})\} \tag{3}
```

still almost covers. We give the proof assuming the estimate on distant phases in §3 below. It applies just as well with $`M_X`$ in (3).

## 2. Choosing the resonant rows

Suppose $`p_N(U)\ge\eta>0`$ along a subsequence. Work along it. Choose a large fixed integer $`J`$ depending on $`\eta,\epsilon`$ and a large fixed constant $`F\ge1000`$. These choices are specified at the end. Put

```math
A=\exp(\sqrt{\Omega}\,R\log R),\qquad
Y=X^{\sigma/(2000J)},\qquad H_j^*=X^{1-\sigma/3}Y^{-10j}
  \quad(1\le j\le J).
```

Thus $`\log A/(R\log R)\to\infty`$ and $`\log Y/(R^2\log A)\to\infty`$. In particular $`Y\ge A^F`$ eventually. We have $`H_j^*\ge X^{1-\sigma/3-0.005\sigma}\ge X^{0.65}`$ and $`H_j^*Y^2<X`$. At stage $`j`$ define narrow and wide classes by the availability of a reduced rational $`r/q`$ as follows.

```math
\begin{array}{lll}
  \text{narrow}& q\le Y^2,& |v\theta-r/q|\le 1/(N H_j^* Y^2),\\
  \text{wide}& q\le Y^2,& |v\theta-r/q|\le Y^2/(N H_j^*).
\end{array}
```

Each wide class is contained in the next narrow one. Thus some stage has at most $`N/J`$ wide rows outside the narrow class. Delete these at cost at most $`2/J`$ in avoidance. Write $`H^*`$ for the chosen parameter and $`H=\lfloor H^*\rfloor`$. All estimates may be taken uniformly over the fixed finite number of stages. Call narrow rows resonant, and the other remaining rows far. Each row satisfying (1)'s tolerance is resonant with $`q=1`$. In the resonant class the rational is unique by spacing. Its denominator will be called $`q_0(v)`$.

Put $`P=P_X`$. Choose $`T\in[R_X^3/J_s,2R_X^3/J_s]`$ for which only $`o(N)`$ resonant rows have

```math
T<\max_{p<P}\nu_p(q_0(v))\log p\le T+6R_X.
```

The maximum over no primes is zero. Averaging gives a bound $`6N J_s/R_X^2=o(N)`$. Discard these rows and put

```math
D=\prod_{p<P}p^{\lfloor T/\log p\rfloor}\mid E_X,\qquad
\vartheta=D\theta.
```

We have $`D=X^{o(1)}=Y^{o(1)}`$. We will **not** need $`D`$ small compared with $`A`$. On the remaining resonant rows write

```math
v\vartheta=r_v/q_v+e_v,\qquad (r_v,q_v)=1,\qquad
q_v=q_0(v)/(D,q_0(v))\le Y^2,\qquad |e_v|\le D/(N H^* Y^2). \tag{4}
```

The core $`q_v=1`$ lies in $`U`$ since $`E_X/D`$ is integral and $`E_X=X^{o(1)}`$, $`H^*>X^{1-\sigma}`$ with a fixed exponent margin. It contains every row satisfying the tolerance in (1). Thus there are at most $`(1/2-\epsilon)N`$ retained noncore rows, including the far ones. Call $`q_v>1`$ rough if all its prime factors are at least $`P`$, and exceptional otherwise. Every exceptional denominator has some $`p<P`$ with $`p^{\nu_p(q_v)}>L_X^6`$, by using the maximizing prime before cancellation. Consequently

```math
\sum_{q\ \text{distinct exceptional}} \frac1q=o(1),
  \qquad \sup_{1\le d\le X^2}\sum_{p\mid d,\ p\ge P}\frac1p=o(1). \tag{5}
```

For the first estimate sum over multiples up to $`Y^2\le X`$ of the least power of each $`p<P`$ exceeding $`L_X^6`$, at cost $`O(P(1+L_X)/L_X^6)`$. For the second use the reciprocal prime estimate between $`P`$ and $`L_X`$, and at most $`2L_X/\log L_X`$ factors above $`L_X`$, as in [Fibers §1](../fixed-height/fibers.md). This bound will be used even when $`d>A`$.

Sample $`t`$ uniformly on $`[0,1)`$ and $`m`$ uniformly on $`\{0,\ldots,H-1\}`$ independently. The actual time $`t+m\vartheta`$ is uniform modulo one. In every resonant row replace the phase by $`vt+m r_v/q_v`$. The total comparison error is $`O(D/Y^2)=o(1)`$ by (4) and translation of the hit arc. Far rows use the actual time.

## 3. What is required of the far rows

Each far row satisfies

```math
|v\vartheta-r/q|>Y/(NH^*)\qquad (1\le q\le Y,\ r\in\mathbb Z).
```

Indeed dividing a violating approximation by $`D`$ would put the row in the wide class, since $`D\le Y`$.

Let $`n_f`$ count the far rows and put $`\beta_f=2n_f/N`$. Use a nonnegative count $`Z(t,m)`$ dominating the indicator of at least one far hit at $`t+m\vartheta`$. For some $`0\le\beta\le\beta_f`$ we ask that, outside a set of $`t`$ of measure $`o(1)`$, simultaneously for all $`1\le d\le A^{F/1000}`$ and residues $`c`$ modulo $`d`$,

```math
\mathbb E_m Z(t,m)\mathbf1_{m\equiv c\ (d)}
  =d^{-1}(\beta+O(A^{-F/100})). \tag{6}
```

The same estimate with $`Z`$ and $`\beta`$ replaced by one holds by counting, since $`A^F\le Y\le X^{\sigma/1000}`$ and $`H\ge X^{0.65}/2`$. The number of shifts and all estimates are uniform in the residue under consideration.

## 4. Projected centers and consistency

For each resonant row with $`q_v>1`$, a hit after the replacement is equivalent to

```math
\left|t-\frac{j}{q_v v}\right|\le \frac1{Nv},
  \qquad m r_v\equiv -j\pmod{q_v} \tag{7}
```

for some integer $`j`$. Each row has at most one such center at a fixed $`t`$. Take real lifts when testing the displayed distances. An active row at a given center is one satisfying the interval condition, whether or not the congruence holds.

Except on a set of $`t`$ of measure $`o(1)`$, all active rows at each shared center have the **same rational** $`r_v/(q_v v)`$. To verify this, write $`A_v=q_v v`$. If two such rationals differ, their separation is at least $`(A_v,A_w)/(A_v A_w)`$. By (4) both are within $`D/(vN H^*Y^2)`$ or $`D/(wN H^*Y^2)`$, respectively, of $`D\theta`$. Therefore

```math
(A_v,A_w)\le D q_v q_w(v+w)/(N H^*Y^2).
```

There are $`(A_v,A_w)`$ shared centers modulo one, and the overlap per center is at most $`2/(N\max(v,w))`$. Summing over at most $`N^2`$ pairs gives $`O(D Y^2/H^*)=o(1)`$.

At such a shared center $`z`$ write the common rational as $`r/s`$ in lowest terms with $`s>0`$. Then

```math
q_v=s/g_v,\qquad r_v=r(v/g_v),\qquad
j=z s(v/g_v),\qquad g_v=(v,s).
```

Here $`v/g_v`$ is a unit modulo $`q_v`$. Thus $`zs`$ has denominator coprime to $`q_v`$, and the congruence in (7) simply says $`m r\equiv-zs\pmod {q_v}`$. All rows there have mutually consistent tests at every prime power. This conclusion uses equality of the rationals on their real lifts, which was ensured above.

For each fixed $`q_v`$ at a center retain only the widest interval, belonging to the least available speed there. The shorter intervals it contains have the same congruence when active, except on the negligible set of $`t`$ just excluded. This deterministic deletion works separately at every center. In particular the profile of remaining radii and weights $`1/q_v`$ is the same at every reduced numerator of each reduced denominator. Indeed the original availability at a reduced fraction with denominator $`k`$ just requires $`k\mid q_v v`$. Every radius is at most $`1/(2k)`$ as $`q_v\le Y^2\le N/2`$ eventually.

Split the noncore resonant rows into rough rows with $`q_v\le A`$ and a second class consisting of all other noncore resonant rows. Denote their sizes before merging by $`n_r,n_e`$ and put $`\beta_r=2n_r/N,\ \beta_e=2n_e/N`$. Let $`c_z(t)`$ be the sum of active weights $`1/q_v`$ in the first class at $`z`$ after merging. Write $`\Lambda=\sum_z c_z`$. Its integral is at most $`\beta_r`$. The second class includes all exceptional denominators, and also **every** $`q_v>A`$.

At a given time outside the null-in-the-limit exception for shared centers, all the active $`q_v`$ at $`z`$ divide a common $`s\le Y^2 N^C\le N^{C+1}`$, by (4) and the common rational there. This also holds at a single active row. Uniformly for such integers $`s`$,

```math
\sum_{\substack{q\mid s\\q>A}}\frac1q\le
  A^{-1/R}\prod_{p\mid s}(1-p^{-1+1/R})^{-1}
  \le A^{-1/R} R^{O_C(1)}=o(1).
```

For primes up to $`\log N`$ use $`p^{1/R}\le e`$ and the reciprocal prime bound. The remaining $`O_C((\log N)/R)`$ prime factors each cost $`O(1/\log N)`$ in the logarithm. The last limit uses $`\log A/(R\log R)\to\infty`$.

Together with (5) this gives a deterministic bound $`w_N=o(1)`$ for the second class's total active weight at each center off the exceptional set. Clip that class's full profile to $`w_N`$ separately at each center **before** excluding any times, and let $`G(t)`$ be the sum of those clipped profiles. For $`\lambda>0`$ also put

```math
Q_\lambda(t)=\sum_z\min(\lambda,c_z(t)).
```

The entries at each center are decreasing step profiles in distance, identical at all reduced numerators for each reduced denominator. Clipping preserves these properties. By [the weighted variance inequality](../fixed-height/scales.md),

```math
\int Q_\lambda\le\beta_r,\qquad \int G\le\beta_e,\qquad
\operatorname{Var} Q_\lambda\ll\sqrt\lambda \quad(0<\lambda\le1),\qquad
\operatorname{Var} G=o(1). \tag{8}
```

In particular off the exceptional set the retained active resonant tests outside the core have total weight $`\Lambda+G`$. The clipping in $`G`$ incurs no loss there.

## 5. Avoiding the heavy centers

For now fix $`C_0>1`$ and $`0<\lambda<1`$. At a $`t`$ with $`\Lambda\le C_0`$ call a center heavy if $`c_z>\lambda`$. There are at most $`J_0=\lceil C_0/\lambda\rceil`$ such centers. Let $`B`$ denote the event that all active **rough** tests with $`q_v\le A`$ at the heavy centers fail. Work first in the ideal probability measure on $`m`$ with independent uniform coordinates at different primes and compatible digits at all powers of the same prime. Write $`b_*(t)`$ for its probability of $`B`$.

By the conditioning proof in [Fibers §3](../fixed-height/fibers.md), uniformly on the good set of $`t`$,

```math
b_*\ge \exp(-4C_0),\qquad
\Pr_{\mathrm{id}}(m\equiv c\pmod d\mid B)\le (1+o(1))/d
  \quad(1\le d\le Y^2). \tag{9}
```

Indeed, given avoidance of any subfamily of the heavy tests, first require only those avoidances with moduli coprime to $`d`$. These do not affect residues modulo $`d`$. For the other tests select one prime dividing both the test modulus and $`d`$. By §4, at each prime there is at most one forbidden first digit per center. Avoiding these digits costs at most $`J_0\sum_{p\mid d, p\ge P}1/p=o(1)`$ independently of the coprime conditions and implies all remaining avoidances. This proves the upper bound whenever the conditioning event is positive. Apply it successively with $`d=q_v`$ for each heavy test, starting with the empty event. Every conditional hit probability is at most $`2/q_v`$, with $`q_v\ge P\to\infty`$. The total of $`1/q_v`$ is at most $`C_0`$, proving positivity and the lower bound.

For the actual finite law of $`m`$, fix any $`\zeta>0`$. By taking $`F`$ sufficiently large in terms of $`J_0,\zeta`$ we have, uniformly on the same good set of $`t`$ satisfying (6),

```math
\begin{aligned}
  |\Pr_m(B)-b_*|&\le\zeta,\\
  \mathbb E_m[Z(t,m)\mathbf1_B]&\le\beta_f b_*+\zeta,\\
  |\Pr_m(B,\ m\equiv c\pmod d)-\Pr_{\mathrm{id}}(B,\ m\equiv c\pmod d)|
  &\le\zeta/d \qquad(1\le d\le Y^2).
\end{aligned} \tag{10}
```

We detail the dependence on the powers of $`A`$. This is the one-dimensional [local sieve of Polynomial height](../polynomial-height/transfer.md#8-transfer-of-the-moments-including-external-weights). Take the measure of $`m`$ with weight either one or $`Z(t,m)`$. Equation (6) and its unweighted version give relative-to-grid errors $`O(A^{-F/100})`$ on each residue of moduli $`\le A^{F/1000}`$, with respective mass factors one and $`\beta`$.

Only the unweighted measure needs an external prescription with $`d>1`$. For weight $`Z`$ use $`d=1`$ throughout. Prescribe $`m\equiv c\pmod d`$ and multiply the measure by $`d`$, allowing $`d=1`$. At each relevant prime discard tests requiring at least two further digits of agreement beyond the prescribed digits. At each prime these tests imply at most $`J_0`$ possible next two-digit strings by §4. This changes either mass by $`O(J_0\sum_{p\ge P}p^{-2})=o(1)`$ by (6) for the weighted measure at $`p^2\le A^2`$, and by elementary counting for the unweighted measure at $`dp^2\le Y^2 A^2\ll H`$. Tests already decided may be evaluated immediately. For each prime in the remaining tests mark it active if its next fresh digit matches any of the at most $`J_0`$ requested digits. The resulting decision is a function of the active primes and their digit values. The ideal conditional probability of activity at $`p`$ is at most $`J_0/p`$.

In the bands $`A^{2^{-l-1}}<p\le A^{2^{-l}}`$ for $`l\ge0`$, the ideal expected number of active primes in each band is at most $`C_1 J_0`$ for an absolute $`C_1`$, by the same prime estimate as in [Polynomial height](../polynomial-height/transfer.md). Take an even integer $`k_l\in[K_1+l,K_1+l+2]`$ with $`K_1`$ a sufficiently large fixed integer. For each band and each pattern of at most $`k_l`$ active primes and digits, require the prescribed digits, and majorize inactivity of the remaining primes by the Bonferroni sum through order $`k_l`$. It is nonnegative with excess bounded by the next binomial coefficient on their active count. For more than $`k_l`$ active primes use the overflow majorant $`\binom{Y_l}{k_l+1}`$ for the whole band count $`Y_l`$. By ideal independence the sum of expected excesses of these pattern majorants per band is bounded by

```math
(e^{C_1 J_0}+1)(C_1J_0)^{k_l+1}/(k_l+1)!.
```

Indeed the sum of the probabilities of prescribed activations alone is at most $`e^{C_1J_0}`$, and the next factorial moment on the unused primes has the indicated upper bound. The overflow probability also has the factorial bound. Multiply over bands and sum over all acceptable patterns, accepting all overflows for an upper estimate. The ideal error tends to zero as $`K_1\to\infty`$ uniformly, by summability of these errors and the product bound. Use the complementary decision for a lower estimate.

Each expanded term prescribes fresh digits at primes of product at most

```math
A^{\sum_l(2k_l+1)2^{-l}}\le A^{4K_1+14}.
```

The number of terms is at most $`A^{3(4K_1+14)}`$ for large $`N`$. To see this, for each such squarefree product $`S`$ the digit assignments number at most $`S`$. A support prime is used either as a prescribed entry, an inclusion-exclusion entry, or an overflow entry. These markings recover each band's choice including overflow, since an overflow uses at least one entry. The markings cost at most $`3^{\omega(S)}\le S`$ as the primes are at least $`P>3`$. An empty support in a band admits only the empty choice. Sum $`S^2`$ over the available products. Any prescribed fresh digit at a prime already dividing $`d`$ uses just one new factor there. Hence the moduli are at most $`d A^{4K_1+14}`$. Choose $`K_1`$ first in terms of $`J_0,\zeta`$ and then $`F>10^5(4K_1+15)`$. With weight $`Z`$ we have $`d=1`$, and (6) gives total error $`o(1)`$ upon summing over the expansion. In the unweighted case each prescribed residue differs from its ideal mass by at most $`1/H`$, even for moduli above $`A^{F/1000}`$. Thus after scaling by $`d`$ the total expansion error is at most

```math
Y^2 A^{3(4K_1+14)}/H=o(1),
```

since $`Y\ge A^F`$ and $`H\ge Y^{600}`$. The ideal excesses may be made less than $`\zeta/4`$ since $`\beta\le\beta_f\le 1`$. This proves (10).

## 6. Conclusion

The set of $`t`$ avoiding the core has measure at least $`\eta`$ since that list lies in $`U`$. Choose $`C_0`$ large enough that $`\Lambda>C_0`$ costs at most $`\eta/8`$. By (8) choose $`\lambda`$ small enough that $`Q_\lambda>\beta_r+\epsilon/4`$ costs at most $`\eta/8`$. Also $`G>\beta_e+\epsilon/4`$ costs $`o(1)`$. The other exceptions of §§3–4 cost $`o(1)`$. This leaves measure at least $`\eta/2`$ of core avoidance with all the estimates above.

At each such $`t`$, the remaining resonant hit tests outside $`B`$'s forbidden tests have total weight at most $`Q_\lambda+G\le\beta_r+\beta_e+\epsilon/2\le2`$. By (9) and (10) the probability of $`B`$ and no remaining hit is at least

```math
b_*\left(1-\beta_f-(1+o(1))(\beta_r+\beta_e+\epsilon/2)\right)-4\zeta
  \ge \epsilon\exp(-4C_0)
```

for $`\zeta`$ sufficiently small and $`N`$ large. Here $`Z`$ upper bounds the indicator of any far hit, and $`\beta_f+\beta_r+\beta_e\le1-2\epsilon`$. Taking account of errors and deletions gives

```math
p_N(V)\ge (\eta/2)\epsilon\exp(-4C_0)-2/J-o(1).
```

All constants can be fixed in the order $`C_0,\lambda,\zeta,K_1,F,J`$, the final $`J`$ so large that this bound stays positive. All choices are fixed before sending $`N\to\infty`$. Thus (6) proves the transfer (3).
