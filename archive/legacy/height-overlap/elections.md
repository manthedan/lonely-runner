# The two elections in the return argument

[Main results and proof index](README.md)

Use $`U,T,W`$ from [the reduction](cut.md) in the case of two reference rationals. Assume

```math
C_b(W,W\cap S_\rho(\theta))\le1+\delta_0 \tag{1}
```

for a sufficiently small absolute $`\delta_0>0`$. We will apply the [two-time argument with shared credit](../weighted-returns/comparison.md). There are two points to check. We retain the winners in $`U`$, but some of the speeds giving credit in (1) can lie outside $`U`$. Also the two-time argument needs a separate election at each rational direction. We treat both issues by [the projected overlap estimate](projection.md).

## 1. Classifying the speeds

Apply the construction of [two gaps and the multiplier](../height-grid/transfer.md#1-two-gaps-and-the-multiplier) to $`W`$ at angle $`\theta`$, with the parameter $`X`$ of [the reduction](cut.md#1-the-lists). Use the height parameter $`\max(2,U_*/N^2)`$ to choose the gaps and require also $`\log L=o(\log A)`$. This is possible by starting the construction with

```math
1+\log L+\log\log(3\max(2,U_*/N^2))=o(\log X)
```

in place of its initial logarithm. The classification uses only pigeonholing and rational spacing. It makes no assumption on the heights of the input speeds or the number of near speeds.

We record the properties we need. There are $`A,Y\to\infty`$,

```math
\log L=o(\log A),\quad \log A=o(\log Y),\quad
\log Y=o(\log X),\quad X^{1/2}\le H\le X^{3/4},
```

and an integer $`D=A^{o(1)}`$. Write $`\vartheta=D\theta`$. Assign each speed its rational $`r_v`$, if present, with

```math
q_v=\operatorname{den}(v r_v)\le N^{1/16},\qquad
|v(\vartheta-r_v)|\le N^{-1+1/16}.
```

After discarding $`o(N)`$ labels of $`U`$, each assignment satisfies one of the alternatives

```math
|v(\vartheta-r_v)|\le1/(NHY^2),\qquad
|v(\vartheta-r_v)|>Y^2/(NH).
```

All assigned denominators are at most $`A`$ or exceed $`Y`$. A speed with an assignment in the first alternative and $`q_v\le A`$ is resonant. Every near speed survives and is resonant with $`q_v=1`$, since its original approximation was an integer and $`DHY^2\le X`$. In particular no speed of $`T`$ is discarded.

Write $`C`$ for the core of resonant speeds with $`q_v=1`$, including $`T`$. Write $`W_r`$ for the other resonant speeds and $`W_f`$ for all remaining speeds after discards. Both of these outside lists lie in $`U`$. Use $`W_r`$ for the full resonant outside list even when a slope index $`r`$ varies. For the tower argument put

```math
R=\log\log A,\qquad P=(\log A)e^{-\sqrt R}/R^3.
```

As in the cited choice of $`D`$, each $`q_v\le A`$ has all prime factors at least $`P`$ or has a power of a prime below $`P`$ exceeding $`(\log A)^6`$. Also $`\sup_{d\le A}\sum_{p\mid d,\ p\ge P}1/p=o(1)`$.

## 2. When an outside speed shares a center

For $`v\in U`$ and $`u\in W`$, write $`u/v=x/y`$ in lowest terms. At a shared center $`z`$ we have $`y\mid vz`$. Since $`y\mid a_v e_u`$ and $`e_u\le J=N^{o(1)}`$, if $`y>N^{1/100}`$ then

```math
\gcd(vz,a_v)\ge y/e_u>N^{1/200}
```

eventually. The sum of lengths $`2/(Nv)`$ of all intervals of $`v\in U`$ satisfying this last gcd condition is $`o(1)`$.

Indeed $`a_v\mid v`$ and $`a_v\le L^2 H_0\le N^3`$ eventually. For uniform $`n\bmod v`$ the probability is at most $`\tau(a_v)N^{-1/200}=o(1)`$ by the divisor bound, writing $`\tau`$ for the number of positive divisors. This excludes all such centers of $`v`$ at once, independently of $`u`$.

For each center won in $`U`$ by $`v\in W_f`$ choose at most one resonant speed $`u\in C\cup W_r`$ giving that center. The sum of the **shorter** lengths over these choices is $`o(1)`$. Indeed for $`u/v`$ outside $`[Y^{-1/3},Y^{1/3}]`$ the shorter length is at most $`Y^{-1/3}`$ times the longer. Every interval can be used at most once, so these terms cost $`O(Y^{-1/3})`$. By the preceding estimate we may also require $`y\le N^{1/100}`$. Then $`x\le Y^{1/3}N^{1/100}`$ and

```math
\operatorname{den}(v r_u)\le x q_u\le N^{1/16},\qquad
|v(\vartheta-r_u)|\le Y^{1/3}/(NHY^2).
```

Thus $`v`$ has assignment $`r_v=r_u`$. Its error obeys the first alternative of §1, so $`q_v>Y`$ because $`v\in W_f`$. Use [the overlap estimate](projection.md#1-two-families-of-speeds) with these far labels and all resonant labels as the two families, taking their assigned slopes. This gives the desired bound even if there are several eligible choices at a center.

Two resonant speeds $`v,u`$ with distinct slopes, including speeds from $`T`$, satisfy

```math
\frac{\gcd(v,u)}{q_v q_u v u}
  \le |r_v-r_u|\le \frac{1/v+1/u}{NHY^2}.
```

Here $`\gcd(v,u)`$ also counts their common actual centers per period. Multiplying by the shorter length and summing over all such pairs of speeds gives $`O(A^2/(HY^2))=o(1)`$.

## 3. Separate winners and the total charge

At each resonant slope $`r`$ repeat the election using only its resonant speeds in $`U`$, including core speeds of that slope in $`U`$. The total of the new winning lengths of $`W_r`$, beyond wins in $`U`$, is $`o(1)`$. Indeed at a center with several new winners we can pay for all but the widest by the distinct-slope estimate in §2, pairing each with the widest. For the widest consider the original winner there in $`U`$.

* A discarded original winner costs $`o(1)`$ in total by the number discarded.
* A resonant original winner must have a different slope, so §2 applies.
* A far original winner is handled by the shorter-length estimate of §2, choosing this one resonant speed at the center.

These bounds persist when each length $`\ell`$ is narrowed to $`(\ell-h)_+`$ for any $`h\ge0`$.

On $`O=W_r\cup W_f`$ retain winners from the original election in $`U`$. At $`v\in W_r`$ remove a winning center $`z`$ if any core speed $`u\in C`$ satisfies

```math
u\le b v,\qquad uz\in\mathbb Z,\qquad r_u=r_v. \tag{3}
```

This rule includes all core competitors in $`T`$. Write $`\beta_v`$ for the resulting retained fraction of centers at $`v`$. The masks are nonincreasing under divisibility of the numerator gcd. We claim

```math
M:=\frac2N\sum_{v\in O}\beta_v
  \le C_b(W,W\cap S_\rho(\theta))+o(1)
  \le1+\delta_0+o(1). \tag{4}
```

At a center retained at $`v\in O`$, if the center is charged in $`W`$ the charge is at least $`2/(Nv)`$ since $`U\subseteq W`$. Otherwise some near $`u\in W`$ with $`u\le b v`$ shares that center, and $`u`$ is in $`C`$. For $`v\in W_r`$ the two slopes must differ by (3). For $`v\in W_f`$ we can choose one such $`u`$ per center. In both cases the length at $`v`$ is at most $`b`$ times the shorter length and §2 gives $`o(1)`$ after summation. This proves (4). In particular no election is required on a divided list containing $`T`$.

## 4. The shifted union

We specify how to use [the shifted-center estimate](../weighted-returns/resonant.md#4-centers-after-shifting) in this setting. For integer shifts $`0\le m'<H`$ replace $`t+m'\vartheta`$ by $`t+m'r_v`$ on the resonant labels. This costs $`O(1/Y^2)`$ in probability for the original tests and for midpoint tests at any displacement, since the phase error after translation is at most $`1/(NY^2)`$ for each label. All core tests now use $`t`$.

For $`v\in W_r`$ a shifted center $`z`$ has $`q_v v z`$ integral and asks for $`v(z+m'r_v)`$ integral. Before taking the union remove its test if a core speed $`u\le b v`$ of the same slope gives $`uz`$ integral. This is exactly (3) after shifting. At every fixed slope and center the congruences are compatible in each prime coordinate as in the cited argument.

Use ideal uniform residues for $`m'`$ at all moduli. Let $`p_{z,h}(x)`$ be the sum over slopes of the corresponding union probabilities, requiring $`x`$ to lie in the interval centered at $`z`$ of narrowed length $`(2/(Nv)-h)_+`$. The union is taken separately at each slope, ignoring zero lengths. Then

```math
\int_0^1\sum_z p_{z,h}(x)\,dx
  \le \sum_{v\in W_r}\beta_v(2/N-vh)_++o(1). \tag{5}
```

Indeed for fixed integer $`m'`$ the widest surviving match at a given slope $`r`$ and center $`z`$ comes from the separate election of §3 at $`z+m'r`$, with the extra deletion (3). If a member of $`U`$ in the core wins there, all outside matches are removed. Any core member of $`T`$ can also remove matches by (3). If the smallest outside match is removed so are all larger ones there. Averages over a full common period in $`m'`$ thus cost the corresponding separate winning lengths including the deletion. The extra wins over the original election cost $`o(1)`$ by §3.

The [clipping estimate](../weighted-returns/resonant.md#5-clipping-the-profiles) now applies unchanged. Each profile depends only on the reduced denominator of $`z`$ and the distance to it, since (3) after shifting uses ordinary divisibility at $`z`$. Each possible radius is at most half the reciprocal of that denominator since $`q_v\le A=o(N)`$. Outside a set of measure $`o(1)`$ in $`t`$, active outside tests at a fixed projected center have only one slope. Indeed the number of centers common to the two shifted grids of $`v,v'`$ per period is $`\gcd(q_v v,q_{v'}v')`$. For different slopes this is at most $`q_v q_{v'}(v+v')/(NHY^2)`$ by rational spacing. Use the same shorter-length bound as in §2. These facts and (5) give all the shifted union estimates with the original retained mass (4).
