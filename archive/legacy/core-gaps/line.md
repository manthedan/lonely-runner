# A stationary covering of the line

[Main results and proof index](README.md)

Let $`\nu`$ be a finite measure on $`[0,\infty)`$, and write

```math
\rho(du,de)=\nu(du)\,de/2,\qquad m=\nu([0,\infty)),\qquad h=\nu(\{0\}).
```

Consider locally finite random point measures on $`[0,\infty)\times\mathbb R`$. Suppose they have first intensity $`\rho`$ and ordered second factorial measure bounded above by $`\rho\otimes\rho`$. This means

```math
\mathbb E\sum_i f(u_i,e_i)=\int f\,d\rho,\qquad
\mathbb E\sum_{i\ne j}g(u_i,e_i,u_j,e_j)\le\int g\,d(\rho\otimes\rho)
\tag{1}
```

for all nonnegative measurable tests. Point $`i`$ covers $`s\in\mathbb R`$ when $`|e_i+s u_i|\le1`$.

**Line theorem.** Suppose $`h<1`$. If for every $`L>0`$ and $`\epsilon>0`$ one can choose such a law with expected uncovered fraction at most $`\epsilon`$ on $`[-L,L]`$, then

```math
m>3/2+10^{-9}.
```

Only the two moment conditions and the common measure $`\nu`$ must persist through these choices.

## 1. Passing to one stationary law

Take $`L\to\infty`$ and $`\epsilon\to0`$. Independently choose $`s`$ uniformly in $`[-L,L]`$ and replace every $`e_i`$ by $`e_i+s u_i`$. This preserves (1) and gives probability of missing zero at most $`\epsilon`$. By the first moment bound on a compact exhaustion the resulting point measures are tight for vague convergence. Indeed one may bound counts on successive relatively compact open sets with summable exceptional probabilities, which gives a relatively compact set of counting measures, retaining multiplicities. Take a subsequential limit in distribution.

For nonnegative continuous tests of compact support the first moments pass to this limit by the bounded second moments of compact counts. Factorial sums against such tests on the product are continuous under vague convergence, by subtracting the diagonal from the product measure. Truncating the sums and then removing the cap gives the upper bound in (1), and hence both assertions for all nonnegative tests by measure approximation. This reasoning also works for sequences with converging first moment measures and a limiting upper bound on the second factorial measures, tested against nonnegative continuous functions of compact support.

The limit is stationary under $`(u,e)\mapsto(u,e+t u)`$, since adding any fixed $`t`$ changes the averaging law by $`o(1)`$ in total variation. Zero is covered almost surely. Indeed before the limit the probability of coverage by $`u\le U`$ is at least $`1-\epsilon-\nu((U,\infty))`$ by (1). A hit in the compact set $`[0,U]\times[-1,1]`$ is a closed event, so take the limit and then let $`U\to\infty`$. Stationarity and integration give coverage almost everywhere on the line, almost surely.

Write $`m_+=m-h`$. Then

```math
m_+\ge1. \tag{2}
```

To see this, average the number of covering points of positive velocity on $`[-L,L]`$. The result is a sum of the function

```math
f(u,e)=\frac1{2L}\int_{-L}^L 1_{\{|e+s u|\le1\}}\,ds
```

over $`u>0`$. Its mean is $`m_+`$, and (1) bounds its variance above by

```math
\int_{u>0}f^2\,d\rho\le\int_{u>0}\min(1,1/(Lu))\,d\nu(u)=o(1)
```

as $`L\to\infty`$. With probability at least $`1-h>0`$ no zero-velocity point covers the line, in which case the average is at least one.

## 2. Counting the union of the cores

Fix $`\lambda>0`$. For $`u>0`$ the covering interval has center $`-e/u`$ and radius $`A=1/u`$. Its **core** is the concentric interval of radius $`a=A-\lambda`$ if $`A>\lambda`$, and is empty otherwise. A zero-velocity point has the whole line as its core if $`|e|\le1`$, and has empty core otherwise. Put

```math
b=\int\min(1,\lambda u)\,d\nu(u).
```

For $`K`$ the number of cores containing zero, set

```math
c=\mathbb E K=m-b,\qquad d=\mathbb E(K-1)_+.
```

We claim

```math
1\le\Pr(K>0)+b^2/2,\qquad
d\le m-3/2+(b-1)^2/2. \tag{3}
```

This uses the [integrated bound](../central-layers/line.md#2-an-integrated-bound) with one charge whenever any core is present. We give the details, including the treatment of unbounded speeds.

Use dilations $`1\le r\le1+\delta`$ where $`0<\delta<1`$. Multiply all interval and positive core radii by $`r`$, and take a whole-line interval and core for each $`u=0`$, $`|e|\le r`$. Use only points with $`u\le U`$ and $`|e|\le3+(2+2\lambda)U`$, a finite collection almost surely. Write

```math
I=[-1,1],\qquad J=[-2-2\lambda,2+2\lambda],
```

and denote covered lengths in these sets by $`G_I(r)`$ and $`G_J(r)`$. The error cutoff loses no coverage in $`J`$ at velocities at most $`U`$.

At $`s\in I`$ let $`P(s,r)`$ be the indicator that a core covers $`s`$, plus one for each ordered pair of distinct points with positive velocities and centers $`s-x,s+y`$ whose original radii $`A,C`$ satisfy

```math
x\ge r(A-\lambda)_+,\qquad y\ge r(C-\lambda)_+,\qquad
r|A-C|\le x+y\le r(A+C). \tag{4}
```

For almost every $`r`$,

```math
G_I(r)\le\int_I P(s,r)\,ds+rG'_J(r). \tag{5}
```

This is immediate with a whole-line core. Otherwise discard contained intervals, keeping one copy in case of repetitions. For a covered $`s`$ outside all cores, away from centers and endpoints, suppose a covering interval has center on the left. Take the largest right endpoint among the remaining intervals centered to the left of $`s`$. It lies in $`(s,s+r\lambda]`$ and hence inside $`J`$. If met by an interval extending farther right, the latter is centered to the right of $`s`$. They yield (4) since neither contains the other and no core covers $`s`$. Otherwise charge the exposed endpoint. Use the reflected argument for a covering interval centered on the right. Each exposed endpoint is charged on a set of length at most the corresponding dilated radius. Between the finitely many changes of endpoint order, boundary crossings and whole-line jumps, $`G'_J`$ sums the original radii at the exposed endpoints inside $`J`$. This proves (5).

The expected core indicator at each $`s`$ is at most $`\Pr(K>0)+\delta c`$, by stationarity and (1) applied to the added core regions. For (4) subtract the two lower bounds on $`x,y`$. The new sum ranges from $`r|A'-C'|`$ to $`r(A'+C')`$, with $`A'=\min(A,\lambda)`$ and $`C'=\min(C,\lambda)`$, so the area is $`2r^2 A'C'`$.
 For velocities $`u,v`$ the pair intensity in $`x,y`$ is bounded by $`uv\,dx\,dy\,d\nu(u)\,d\nu(v)/4`$ by (1). Thus pair charges have expectation at most $`r^2 b^2/2`$.

Average (5) over $`r`$ and take expectations. The left side is at least $`\mathbb E G_I(1)`$, and the derivative term is at most $`2\mathbb E(|J|-G_J(1))/\delta`$ since any jumps are upward. As $`U\to\infty`$ these bounds tend to $`|I|`$ and zero by coverage. Taking $`\delta\downarrow0`$ gives the first inequality of (3). Substitution of $`\Pr(K>0)=c-d`$ gives the second.

As $`\lambda`$ increases, $`b`$ varies continuously from zero to $`m_+\ge1`$, allowing the limiting values. Thus $`m\ge3/2`$. In order to improve this bound, suppose

```math
3/2\le m\le3/2+10^{-9}. \tag{6}
```

By (3), whenever $`b`$ is close to one the cores have very little overlap. The [gap argument](gaps.md) now gives a contradiction.
