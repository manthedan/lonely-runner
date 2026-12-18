# The shared-center charge

[Main results and proof index](README.md)

Use the definitions from [the statement](README.md) at a fixed $`b\ge1`$. We use two basic bounds,

```math
C_b(f,T)\le M_f(V\setminus T),\qquad
M_f(V)\le C_b(f,T)+b M(T).
```

These follow center by center. Increasing $`T`$ can only decrease the charge.

## 1. Simultaneous restrictions

The [simultaneous theorem for retained centers](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) holds with the following weaker hypotheses, for a sufficiently small absolute constant $`\delta_c>0`$. Assume the retained intervals almost cover and

```math
C_b(f,\{v\in V:v\le B\})\le1+\delta_c,\qquad
C_b(f,\{v\in V:q\mid v\})\le1+\delta_c
```

for each prescribed divisor $`q`$, with $`Q`$ their lcm. For every $`R_N\to\infty`$ and every $`L_N`$ eventually divisible by every fixed positive integer, the speeds at most $`R_N B`$ divisible by $`Q/\gcd(Q,L_N)`$ almost cover with ordinary intervals.

To see this, for a speed cutoff remove from the masks on $`v>B`$ all centers also supplied by a speed at most $`B`$. Each such deletion persists under increasing the gcd by divisibility, since availability of a competing speed $`u`$ at $`n/v`$ asks that $`v/\gcd(n,v)`$ divide $`u`$. The retained mass above $`B`$ in these thinned masks is exactly the first charge. On the ordinary misses of any core containing the speeds at most $`B`$, the deleted intervals cannot contribute since each is contained in a competing interval of that core. Thus the [speed comparison](../projection-cuts/turnover.md#2-a-speed-cutoff) applies with these thinned masks. Its only use of coverage in the [two-time argument](../projection-cuts/turnover.md#1-a-comparison) is the existence of a retained outside hit on ordinary core misses up to negligible error. This gives more than $`.51N`$ speeds up to $`\sqrt{R_N}B`$.

For a prime power $`G`$ take $`T`$ to be its multiples in $`V`$ and let $`E\subset V\setminus T`$ have $`G/\gcd(G,v)\ge D`$ throughout. Then

```math
M_f(E)\le C_b(f,T)+2b/D.
```

Indeed, use the [prime-power projection](../weighted-returns/cuts.md#1-what-changes-at-a-prime-power). At the $`G`$ lifts of a projected center $`Gz\bmod1`$, the value of $`\ell_z(T)`$ is constant and at most a $`1/D`$ fraction of lifts can be centers of any speed in $`E`$. At each uncharged such center the retained length is at most $`b\ell_z(T)`$. This proves the inequality by summing.

The [relaxation by prime powers](../weighted-returns/cuts.md#2-applying-the-two-time-comparison) now works verbatim with the original masks on the remaining outsiders. Indeed at any lower power of a prime power dividing a prescribed divisor the charge is still at most $`1+\delta_c`$. The construction discards $`o(N)`$ speeds, leaves $`D\to\infty`$ and the original masses on the remaining outsiders are at most $`1+\delta_c+o(1)`$. Take $`\delta_c`$ less than half the allowance in the two-time argument. The [single-prime step](../projection-cuts/turnover.md#3-one-prime-power) and then the [simultaneous count step](../projection-cuts/turnover.md#4-all-conditions-together) prove the assertion.

## 2. Restriction to the smaller list

For the [reduction](remainder.md#1-two-gaps), let $`U=cW`$ and keep the original masks on $`U`$, denoted by $`f|_U`$. For every $`T\subset V`$ uniformly we have

```math
C_b(f|_U,T\cap U)\le C_b(f,T)+o(1).
```

Indeed any newly charged center $`z`$ has a retained speed $`v\in U`$ and an omitted speed $`w\in T\setminus U`$ at that center with $`w\le bv`$. Thus its contribution is at most $`b\min(\ell_z(U),2/(Nw))`$. The sum of these minima is $`o(1)`$ by the [cost of repeating the election](../weighted-returns/normalization.md#2-cost-of-repeating-the-election). The hypotheses there hold since the speed strip $`(B,RB]`$ and the denominator strip $`(J,J^2]`$ among speeds at most $`RB`$ each contain $`o(N)`$ speeds. The estimate only uses the cutoffs, the height bound for $`RB/G`$ and the sizes of these strips.

## 3. The masks to count at a rational approximation

Use [the reduction](remainder.md#1-two-gaps) and suppose

```math
C_b(f|_U,\{cv\in U:\|v\alpha\|\le1/(NX)\})\le1+\delta_0,
  \qquad \alpha=c\theta
```

for a small absolute constant $`\delta_0`$. Apply the [gap and multiplier](../weighted-returns/resonant.md#1-a-gap-for-denominators-and-errors) on $`W`$, which needs no masks. Use its notation $`D`$, $`\vartheta=D\alpha`$, $`H`$, $`H^*`$, $`Y`$, $`A`$, $`P`$, slopes $`r_v`$ and lists $`C,W_r,W_f`$. All qualifying $`cv`$ have $`v\in C`$. In particular $`C_b(f|_U,cC)\le1+\delta_0`$.

On $`v\in O=W_r\cup W_f`$ keep the original masks on $`cv`$ with one deletion. For $`v\in W_r`$ remove the center $`z=n/(cv)`$ when a speed $`u\in C`$ has

```math
u\le bv,\qquad r_u=r_v,\qquad cu z\in\mathbb Z.
```

These thinned masks $`f^*_{cv}`$ remain nonincreasing under divisibility of the gcd. Denote their retained fractions by $`\beta_v`$. We have

```math
M:=\frac2N\sum_{v\in O}\beta_v
  \le C_b(f|_U,cC)+o(1).
```

To verify this, a retained center in these masks that received credit needs some $`u\in C`$ with $`u\le bv`$ and $`cuz\in\mathbb Z`$. When $`v\in W_r`$, the slopes of $`u,v`$ thus differ. The total length at such coincidences is $`o(1)`$ by [cross-class separation](../weighted-returns/resonant.md#2-which-earlier-competitors-matter), since the length at $`v`$ is at most $`b`$ times the shorter one. Scaling both speeds by $`c`$ multiplies the number of shared centers by $`c`$ and divides the lengths by $`c`$.

For $`v\in W_f`$ write $`u/v=x/y`$ in lowest terms. Then $`y`$ divides $`\gcd(n,v)`$. The total length cost of all centers with $`\gcd(n,v)>Y^{1/3}`$ is $`o(1)`$ by the [expected logarithm bound](../weighted-returns/resonant.md#2-which-earlier-competitors-matter) on $`W`$, since $`n`$ uniform modulo $`cv`$ is uniform modulo $`v`$. Otherwise $`x\le b Y^{1/3}`$ and $`y/x\le Y^{1/3}`$. Multiplying the narrow approximation for $`u\alpha`$ by $`y/x`$ yields a wide approximation for $`v\alpha`$, of denominator at most $`bY^{1/3}A`$ and error at most $`Y^{1/3}/(NH^*Y^2)`$. This contradicts the definition of $`W_f`$ and proves the estimate.
