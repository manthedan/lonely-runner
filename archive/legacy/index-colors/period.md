# One step and the conditional mean given its phase

[Results and proof index](README.md)

For a single step, averaging over the inverse branches of its phase is enough at bounded speed scales. We handle higher speeds by smoothing in time.

## Result

Use the [count and winner assignment](README.md#the-count), with $`W_N`$ progression-sparse and no size restriction on the containing list. More generally it suffices that the masks $`r_v(n)\in\{0,1\}`$ depend on $`\gcd(n,v)`$, retain at most one label at each center and satisfy [Observations (4)](observations.md#4-the-arithmetic-inputs) after deleting labels of $`o(1)`$ retained mass. Write

```math
A_N(t)=\sum_{v\in W_N}\sum_{n\in\mathbb Z} r_v(n)
\mathbf1_{\{N(vt-n)\in I_v\}},\qquad M_N=\mathbb E A_N.
```

Use any integers $`g_N\ge1`$. Suppose $`F_N`$ are uniformly bounded, $`m/g_N`$-periodic with $`m`$ a fixed positive integer, and

```math
\lim_{\eta\downarrow0}\limsup_N
  \sup_{|s|\le\eta}\| F_N(t+s/(N^2g_N))-F_N(t)\|_2=0. \tag{1}
```

Average on $`[0,m)`$ or any integer multiple. Then

```math
\mathbb E[(A_N-M_N)F_N]=o(1). \tag{2}
```

This includes any sublist with the original assignment. Progression sparsity is used only through $`o_C(N)`$ intersections with every grid $`g[CN]=\{gj:1\le j\le CN\}`$ uniformly in $`g`$. For winner masks this grid condition already gives the deletion property by [Scale mass (1)](../scale-mass/README.md#2-reduction-to-large-reduced-ratios).

In particular consider one linear observation of horizontal dimension $`d=1`$ without offsets in [Observations §1](observations.md#1-the-observation-space). Allow arbitrary deterministic colors on **every** horizontal index, all rational multiples and all congruence levels. In every joint subsequential limit with $`M_N\to M`$,

```math
\boxed{\mathbb E[A\mid Z,\ \text{all the colors together}]=M.} \tag{3}
```

This includes colors on arbitrarily many nonproportional rays of that lattice. Colors may take values in a fixed compact metrizable space, for example a product of countably many finite alphabets. It also includes several linear observations whose steps have pairwise bounded reduced ratios. For unrelated steps the [joint theorem](quadratic.md) gives a sufficient condition.

Indeed let $`g`$ be the absolute step. The point at original column $`(j,n)`$ has position $`(j/N,N(\pm gjt+n))`$. By [Observations §§2–3](observations.md#2-passing-to-a-conditional-first-moment) every continuous compactly supported test at level $`m`$ is $`m/g`$-periodic and obeys (1). A shift of $`s/(N^2g)`$ acts by a left shear of parameter $`\pm s`$. The colored arrays move with the points. For several steps take their common gcd as $`g`$. Each step divided by $`g`$ is bounded, since all reduced denominators relative to the first step have bounded lcm and their numerators are bounded. Thus the products of tests still satisfy (1), so (2) implies (3) by the same test reduction.

## 1. The bounded-scale projection

We first prove a stronger statement for $`v\le CNg`$ with fixed $`C`$. Take $`m=1`$ initially. Let $`y=gt\bmod1`$. Then

```math
\|\mathbb E[A_N\mid y]- M_N\|_1\longrightarrow 0. \tag{4}
```

The deletion costs $`o(1)`$ in (4) by $`L^1`$ contraction of conditional expectation. Work on the remaining list and keep the original masks throughout. Write $`g=g_N`$ and suppress $`N`$. For each speed reduce

```math
v/g=a/b, \quad b\mid g,\quad (a,b)=1.
```

For $`y\in[0,1)`$ use the $`g`$ inverse branches $`t=(y+u)/g`$, $`0\le u<g`$. Put $`j=bn-au`$. A given $`j`$ occurs for $`g/b`$ choices of $`u`$, with $`n\bmod v`$ running over the class $`b n\equiv j\bmod a`$. Indeed the eligible $`u`$ form one class modulo $`b`$, and successive values increase $`n`$ by $`a`$, giving all $`v/a=g/b`$ distinct residues. Thus

```math
Y(y)=\mathbb E[A_N\mid y]
  =\sum_v \frac1b\sum_{j\in\mathbb Z} f_v(j)\,
\mathbf1_{N(ay-j)\in b I_v}, \tag{5}
```

where $`f_v(j)`$ is the mean original mask over this class and depends only on $`(j,a)`$. Indeed multiplication by units modulo $`v`$ preserves the mask and acts transitively on classes modulo $`a`$ with the same gcd. The unit group modulo $`v`$ surjects onto that modulo $`a`$ by the Chinese remainder theorem since $`a\mid v`$. The coefficient $`f_v(j)/b`$ is the fraction of the $`g`$ lifts of the projected center $`j/a`$ retained at speed $`v`$.

At a rational center $`y_0=c/q\bmod1`$ in lowest terms, put $`s_v(y_0)=f_v(ay_0)/b`$ if $`q\mid a`$, zero otherwise. Then

```math
\sum_v s_v(y_0)\le1. \tag{6}
```

Indeed the subsets of the $`g`$ lifts assigned to different speeds are disjoint. Take $`0\le c<q`$, including $`c=0,q=1`$. Any assigned lift $`(y_0+u)/g`$ must satisfy

```math
b\mid c+q u. \tag{7}
```

This follows by substituting $`j=ac/q`$ in $`bn=j+au`$, since $`(a/q,b)=1`$. These bounds survive further deletions of projected centers.

### Removing a small mass

Fix $`0<\epsilon<1/4`$. Keep only $`b>B`$ and

```math
k=(j,a)=a/q\le b^\epsilon. \tag{8}
```

For fixed $`B`$, speeds with $`b\le B`$ lie in boundedly many grids $`(g/b)[CNb]`$, costing $`o_B(1)`$ by the grid condition. To estimate the remaining loss note $`(j,a)=(n,a)`$. Choose $`0<\theta<1`$ and put

```math
L(a)=\mathbb E_{n\bmod a}(n,a)^\theta
  \le\prod_{p\mid a}(1+C_\theta p^{\theta-1}).
```

The inequality follows by multiplying the local bounds $`1+\sum_{\ell\ge1}p^{(\theta-1)\ell}`$ from the Chinese remainder theorem. For every fixed positive integer $`r`$, $`\sum_{a\le X}L(a)^r\ll_{r,\theta} X`$. Expand the Euler product, count divisibility by each squarefree product using $`X/d`$, and use $`\sum_p p^{\theta-2}<\infty`$. For $`D<b\le2D`$ we have $`a\le 2CND`$, and the pairs $`(a,b)`$ are distinct. By Hölder, using at most $`N`$ labels, the discarded mass on this block satisfies

```math
\text{loss}\le \frac{2K}{N}D^{-\theta\epsilon}\sum_{D<b\le2D} L(a)
  \ll_{C,K,r,\theta} D^{2/r-\theta\epsilon}.
```

Choose $`r>2/(\theta\epsilon)`$ and sum dyadically. The upper limiting $`L^1`$ cost vanishes with $`B\to\infty`$ for fixed $`\epsilon`$. The retained masks in (5) still have the indicated gcd dependence. Below $`Y,f_v,s_v`$ refer to the trimmed version.

### Different projected centers

The part of $`\mathbb E Y^2`$ with different centers on the real line equals

```math
(\mathbb E Y)^2+o(1). \tag{9}
```

Here whole integer displacements between copies of the same center count as different. Widths $`b|I_v|/(Na)`$ in (5) need not be bounded by one. We give the details of the adaptation of Scale mass (7).

For two speeds with parameters $`a,b`$ and $`a',b'`$ set

```math
h=(a,a'),\quad a=h A,\quad a'=h A',\quad
R_*=\frac{\max(b A',b' A)}{N}
  =\frac{H(v,w)}{N}\gcd(b,b'), \quad H(v,w)=\frac{\max(v,w)}{(v,w)}.
```

The last identity uses $`(a b',a'b)=h(b,b')`$. Unfold the first center modulo one and the other on the real line. The gap $`j'/a'-j/a`$ equals $`D/(h A A')`$ where $`D=A j'-A' j`$. Each integer $`D`$ has $`h`$ representatives with $`0\le j<a`$. The overlap kernel as a function of the gap has integral $`d_v d_w`$, sup norm and variation $`O(\min(d_v,d_w))`$, where $`d_v=b|I_v|/(Na)`$, $`d_w=b'|I_w|/(Na')`$. Its support entails $`|D|\le 2K R_*`$. Also

```math
\frac{h R_*}{bb'}\min(d_v,d_w)\le 2K/N^2.
```

Consequently every pair costs $`O_K(1/N^2)`$ for $`D\ne0`$ even without marks, by counting the nonzero integers. The same bound holds for the predicted main term.

For $`D`$ fixed let $`P_D`$ be the mean of $`f_v(j)f_w(j')`$ over the $`h`$ representatives. Write $`\bar f_v,\bar f_w`$ for the individual means modulo $`a,a'`$. We use the prefix estimate [Scale mass §3, equation (7)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), with parameter $`R_*`$ and $`T_0=\max(1,2K)R_*`$. Outside the exceptional pairs described below it gives

```math
\sum_{1\le D\le T}P_D=T\bar f_v\bar f_w+o(T_0),\qquad 0\le T\le T_0
```

uniformly as $`R_*\to\infty`$. Two points about its range matter here.

* Pairs with $`R_*`$ bounded are negligible by the original large-ratio condition. In dyadic blocks $`2^j\le R_*<2^{j+1}`$ the exceptional pairs with $`\sum_{p>j^2,\ p\mid A A'}1/p>j^{-1/2}`$ have the same summable bound as there. Indeed $`H(v,w)<2^{j+1}N`$, and $`A A'`$ divides $`vw/(v,w)^2`$ since the two reduced entries are $`A b'/(b,b')`$ and $`A' b/(b,b')`$. Use the summable estimate of [Observations §4](observations.md#4-the-arithmetic-inputs).
* For fixed $`D`$ the representative average is over one full residue modulo $`h`$, giving exactly the gcd kernel of that proof with speeds $`a,a'`$. Its Bonferroni prefix bound, large-prime error and passage to independent Haar gcds use only $`T_0\ge R_*`$ and $`j=\lfloor\log_2R_*\rfloor`$. They apply unchanged even if $`T_0>h A A'`$. In fact they count divisibility among all integers $`1\le D\le T`$ using $`\lfloor T/d\rfloor`$, and each $`D`$ separately has the same $`h`$ representatives modulo the simultaneous translation. No restriction to one period is needed. Negative $`D`$ have the same mark averages by negation.

Partial summation on both sides of zero gives main term $`aa'\bar f_v\bar f_w d_v d_w/(bb')`$ and error $`o_K(1/N^2)`$ per such pair. Indeed the mesh has density $`hAA'`$ and each mesh point has multiplicity $`h`$, so their product is $`aa'`$. Real endpoints in the prefix estimate allow the continuous integral. First discard bounded dyadic blocks, then let the lower cutoff tend to infinity.

This proves (9).

### Equal projected centers

Set $`d_v^+=2K g/(Nv)`$, an upper bound for $`d_v`$. The remaining contribution is bounded by

```math
\sum_{y_0\in\mathbb Q/\mathbb Z}\sum_{v,w}
s_v(y_0)s_w(y_0)\min(d_v^+,d_w^+). \tag{10}
```

We have $`\sum_{y_0,v}s_v(y_0)d_v^+\le 2K`$ by (5). For $`v/w`$ outside $`[1/L,L]`$ the bound is therefore $`4K/L`$ by (6), charging the slower label.

For each anchor $`y_0=c/q`$ and $`v`$ with $`s_v(y_0)>0`$ put $`X=qg/v=b/k>B^{1-\epsilon}`$. For every comparable contributing $`w`$ its denominator $`b'`$ satisfies

```math
X/L\le b'\le (LX)^{1/(1-\epsilon)}.
```

For fixed $`L,\epsilon`$ and $`B`$ sufficiently large this is contained in $`[X/L,(X/L)^{1+3\epsilon}]`$. By (6)–(7), the sum of the corresponding $`s_w(y_0)`$ is at most the probability that $`c+qu`$ has a divisor in the indicated set of denominators for uniform $`u\bmod g`$. Each such $`b'`$ divides $`g`$ and is coprime to $`q`$. Modulo their lcm the expression $`c+qu`$ is thus uniform, so the probability is at most the natural density of having a divisor in that window. By [the ordinary divisor window](divisors.md#ordinary-divisor-windows) its supremum tends to zero in the order $`B\to\infty`$, $`\epsilon\downarrow0`$. Charge the anchor widths to bound the comparable contribution by $`2K`$ times this supremum.

Combining (9)–(10), the trimmed variance vanishes in the order $`N\to\infty`$, $`B\to\infty`$, $`\epsilon\downarrow0`$, $`L\to\infty`$. The discarded $`L^1`$ terms vanish as well, proving (4). For general fixed $`m`$ put $`t=m s`$ with $`s`$ uniform modulo one, and replace all speeds by $`m v`$. The same masks depend on $`\gcd(n,mv)`$, since the original gcd can be recovered, and unique retention persists. Large reduced ratios are unchanged, and a grid for $`mv`$ pulls back to a grid of at most the same length for $`v`$. This gives (4) with $`y=g t/m\bmod1`$ in the original coordinates.

## 2. Removing the bound on speed

The proof of [Scale mass §4](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) shows the following useful version. For any sublist on the large-ratio list with $`v\ge V_*`$, let $`X`$ count its original retained intervals and let $`X_\Delta`$ be the convolution with uniform probability on $`[-\Delta/2,\Delta/2]`$. If $`\Delta\to0`$ and $`N V_*\Delta\to\infty`$, then

```math
\|X_\Delta-\mathbb E X\|_2=o(1). \tag{11}
```

The proof covers the intervals $`I_v`$ used here. The two-center convolution kernel still has sup norm plus variation $`O(d_v d_w/\Delta)`$ with $`d_v=|I_v|/(Nv)`$, support $`[-2\Delta,2\Delta]`$ eventually, and integral $`d_v d_w`$. Write $`v=ha,w=hb`$ with $`(a,b)=1`$. Use the prefix estimate on both sides with $`T_0=2\Delta hab`$, since $`T_0/(H/N)=2N\Delta\min(v,w)\to\infty`$. The error multiplier $`h T_0 d_v d_w/\Delta`$ is $`O_K(N^{-2})`$, also bounding nonzero determinants directly on exceptional pairs. Diagonal terms cost at most $`\sum_v v d_v^2/\Delta=O_K(1/(NV_*\Delta))`$ in total by uniqueness. The remaining main terms sum to $`(\mathbb E X)^2`$.

Return to the original speeds and time. Equation (11) holds on $`[0,m)`$ by periodicity. By (4) choose $`C_N\to\infty`$ sufficiently slowly that (4) applies on $`v\le C_N N g`$ with the given fixed level. The covariance on this part tends to zero since $`F_N`$ is a bounded function of $`gt/m\bmod1`$. For the other speeds apply (11) with $`V_*=C_N N g`$ and $`\Delta=1/(N^2g\sqrt{C_N})`$. Then $`NV_*\Delta=\sqrt{C_N}`$ and $`N^2g\Delta=1/\sqrt{C_N}`$. Since $`\|X\|_2=O_K(1)`$ by distinct-center domination and $`F_N`$ is continuous under these shifts in $`L^2`$ by (1), replacing $`X`$ by $`X_\Delta`$ costs $`o(1)`$ against $`F_N`$. This proves (2).
