# Exclusion of many lifts for the signed sum

Use the setting of the [projected graph](graph.md#2-a-consequence-for-many-lifts), with the labels in $`[N h/2,N h]`$, $`h,h^{-1}\lesssim1`$. Let $`\psi`$ be smooth with compact support in $`(0,\infty)`$ in a bounded family there. Put

```math
B(\theta)=\sum_{m\ge1}\psi(m/H)F(m\theta).
```

There is a fixed $`c>0`$ such that, for all large indices,

```math
\left|\left\{x:\#\{0\le j<d: |B((x+j)/d)|\ge H^{-c}\}
  \ge dH^{-c}\right\}\right|< H^{1-c}/N.
\tag{1}
```

Here both lists of lifts use integers. The same holds with a simultaneous coprimality restriction $`(m,r_0)=1`$ in the sum, for any polynomially bounded $`r_0`$.

## 1. Reduction

If this fails take a sequence with the lower bounds at subpower losses, by the usual diagonal choice of $`c\to0`$. At each selected lift fix an exact value $`g=(m,d)`$ for which the corresponding part of $`B`$ has magnitude at least subpower. There are only subpower many options. In [the graph proof](graph.md#2-a-consequence-for-many-lifts) retain this same $`g`$ as the initial divisor. It follows that $`g\lesssim1`$. Indeed the projected assignments before lifting have $`\sum q' U\lesssim H/g`$. Each reduced fraction contributes at most $`\lesssim U`$ representatives by separation, so the retained count $`\gtrsim H`$ requires this sum to be $`\gtrsim H`$.

Thus for $`g\lesssim1`$ fixed at each stage this part is large at lifts of measure $`\gtrsim H/N`$ with rational assignments (4). We record a few consequences of the last paragraph of that proof, using $`P,U`$ for the dyadic scales of $`q'`$ and $`U_x`$. For each assigned $`a/q`$ put $`t=N h H(\theta-a/q)`$ using the local difference modulo one. Up to subpowers $`q\asymp dP`$ and $`\max(1,|t|)\asymp U`$ in size. Moreover

```math
P U\lesssim H,\qquad \#\{q\}\lesssim H/(P U),\qquad
q=d q'/h_0,\quad h_0\mid d,\quad h_0\lesssim1.
\tag{2}
```

We require that the sum of the squared magnitudes of the selected part over the assigned fractions, integrated in $`dt`$, be $`\gtrsim H^2`$, by the change of variables. It suffices to disprove this.

## 2. The operator

Fix one $`q`$. Group $`u`$ by $`k=(u,q)`$ and $`m`$ by $`e=(m,q/k)`$. These choices cost subpowers. Write

```math
R=q/k,\qquad s=R/e,\qquad L=H/e.
```

Only $`e\lesssim P`$ need be kept, since $`(m,d)=g\lesssim1`$ and $`q\mid d q'`$. We have $`m=e n`$ with $`(n,s)=1`$. The other restrictions are $`(e n,r_0)=1`$ and $`(e n,d)=g`$.

For $`a`$ coprime to $`s`$ put

```math
Z(a,t)=N^{-1}\sum_{\substack{u=k v\\(v,R)=1}}
f(u)e(a v/s+t u/(N h)).
```

At the fraction $`c/q`$ the selected sum over this piece equals

```math
\sum_{n} \psi(n/L) Z(n c\bmod s, n t/L), \tag{3}
```

with the displayed restrictions above on $`n`$. We work on $`|t|\le U_1`$ where $`U_1\ge1`$ is $`U`$ enlarged by an appropriate subpower to cover all assigned offsets. In input norms enlarge this further by a fixed factor greater than $`\max(1,\sup\operatorname{supp}\psi)`$, calling the result $`U_2`$.

First subtract the mean of $`Z(a,t)`$ over the unit classes $`a`$. This mean equals

```math
\frac{\mu(s)}{\varphi(s)}
  \frac1N\sum_{\substack{u=k v\\(v,R)=1}}f(u)e(t u/(N h))
```

by the Ramanujan sum. The integral of its squared modulus over $`|t|\le U_2`$ is $`\lesssim1/(s^2 k^2)`$, since $`U_2\lesssim H^2/q\lesssim H^2/k`$ is smaller by a power than the period $`N h/k`$ and the number of input labels is $`\lesssim N/k`$. Thus (3) from this mean alone has squared integral summed over unit $`c\bmod q`$ at most

```math
\lesssim q L^2/(s^2 k^2)=H^2/q.
```

We refine the summation over these pieces below.

For the part orthogonal to the mean the squared integral summed over those $`c`$ is

```math
\lesssim k e L (s U)^{1/3} \mathcal E_{k,R,s},\qquad
\mathcal E_{k,R,s}=\sum_{a\in U_s}
\int_{|t|\le U_2} \left(|Z(a,t)|^2+|\partial_t Z(a,t)|^2\right)\,dt.
\tag{4}
```

Indeed each output on $`U_s`$ occurs at most $`k e`$ times. On the positive half-line use the isometry $`t=e^y`$ with factor $`e^{y/2}`$ and insert a smooth input cutoff supported on $`|t|\le U_2`$, identically one where needed. The negative half-line is identical after $`t=-e^y`$. In the counting-measure orthonormal character basis on $`U_s`$, all surviving characters $`\chi`$ are nonprincipal. After Fourier transform in $`y`$ the multiplier, up to sign convention and conjugation, is

```math
\sum_{n}\psi(n/L)(n/L)^{-1/2+i\lambda}\chi(n).
```

The restricted sum has the bound

```math
\lesssim \sqrt{L}\,(s U)^{1/6}(1+|\lambda|/U_1).
```

To see this expand $`(e n,d)=g`$ and the additional coprimality by Möbius inversion into divisibility conditions $`b\mid n`$ with subpower total absolute coefficient. Drop conditions with $`b`$ nonunit modulo $`s`$ and write $`n=b n'`$. One can replace $`\chi`$ on $`n'`$ by the inducing primitive character and include the finitely many extra prime exclusions by the same argument, again with subpower cost. Thus each sum is at a length $`L'\le L`$ on a nonprincipal primitive character of conductor at most $`s`$. The Mellin shift in [the character estimate](../energy-height/finite.md#5-an-estimate-from-characters), with the exponent $`1/6`$ as in [the strengthened estimate](../prime-window/operator.md#3-a-character-estimate), gives for every fixed $`\delta>0`$ the bound

```math
\ll_{\delta,\psi} \sqrt{L'}\,(s(1+|\lambda|))^{1/6+\delta}.
```

There is no pole. This implies the asserted subpower estimate since $`s,U_1`$ are polynomially bounded and the remaining exponent of $`1+|\lambda|/U_1`$ is less than one. Plancherel with one derivative now gives (4), as $`\partial_y=t\partial_t`$ on the original function and the derivative of the cutoff in $`y`$ is bounded.

## 3. Spacing and summation

The sum over $`q`$ of the bounds from the mean in §2 is $`\lesssim H`$, since (2) and the representation $`q=d q'/h_0`$ give at most $`P H^{o(1)}`$ choices of $`q`$ and $`q=H^{1+o(1)}P`$. There are only subpower many choices at each $`q`$ for the remaining divisors.

For the other terms we first use the individual estimate

```math
\mathcal E_{k,R,s}\lesssim k^{-2}. \tag{5}
```

The function $`Z(a,t)`$ is an ordinary Fourier sum in $`a/s+t k/(Nh)`$. The integration arcs about the fractions $`a/s`$ of radius $`U_2 k/(Nh)`$ are disjoint because $`s k U_2\lesssim H^2`$ by (2). Apply Parseval to the sum and its real derivative, which inserts a bounded factor. The scaled integral gives (5). Therefore at fixed $`q`$ the cost (4) is at most

```math
\lesssim kH (sU)^{1/3}/k^2\le H(qU)^{1/3}.
```

For $`P U\ge H^{1/2+\epsilon_0}`$, $`\epsilon_0=\min(\epsilon/10,.01)`$, sum this over at most $`H^{1+o(1)}/(P U)`$ choices of $`q`$ from (2), giving at most

```math
\lesssim H^{7/3}(P U)^{-2/3}
  \le H^{2-2\epsilon_0/3}.
```

Suppose $`P U<H^{1/2+\epsilon_0}`$. For fixed $`k`$ the arcs in the proof of (5) are disjoint even over all distinct $`s`$ now used. Indeed for two denominators $`s_i`$ with corresponding $`q_i`$, $`k s_i\mid q_i\mid d q_i'`$ gives

```math
\operatorname{lcm}(s_1,s_2)\le d q'_1 q'_2/k
  \lesssim H P^2/k.
```

This bounds the reciprocal separation of distinct reduced fractions and $`H P^2 U_2\lesssim H^{2+2\epsilon_0}`$ is smaller than $`N`$ by a power.

The condition $`(v,R)=1`$ in $`Z`$ can be expanded over divisors $`b\mid R`$, imposing $`b\mid v`$. Within each piece this loses only subpowers on squaring. For fixed $`k`$ and one piece for each $`s`$, Parseval on the disjoint arcs now gives

```math
\sum_{s\ {\mathrm{distinct}}}\mathcal E_{k,R,s}
  \lesssim k^{-2}. \tag{6}
```

Indeed at each fixed $`b`$ we can integrate the common squared sum over the full circle, and similarly for the derivative. The total number of labels over $`b`$ at fixed $`k`$ is bounded by $`H^{o(1)} N/k`$ by the divisor bound for $`v\lesssim N`$. This proves (6), including the change of variables factor $`N h/k`$.

For a band $`e\asymp E`$ there are at most $`O(E)`$ pieces for the same $`k,s`$ since $`q=k e s`$. Apply (6) to each position in these lists of pieces. Their total cost in (4) is at most

```math
\lesssim k H\left(\frac{H P U}{k E}\right)^{1/3}E k^{-2}
  \lesssim H^{4/3} k^{-4/3} (P U)\lesssim
H^{11/6+\epsilon_0} k^{-4/3},
```

using $`E\lesssim P`$. The exponent on $`k`$ is summable and the number of bands costs only a logarithm. In both cases we have contradicted the required lower bound $`H^{2-o(1)}`$ for the integrated square. This proves (1).
