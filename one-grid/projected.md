# Sampling all lifts of a grid angle

We write $`e(t)=\exp(2\pi i t)`$ and use the probability circle. Throughout $`H\to\infty`$, $`N=H^{\nu+o(1)}`$ for fixed $`\nu>14/5`$ and $`b`$ is a positive integer with $`b=H^{1+o(1)}`$. All other parameters are between fixed powers of $`H`$. Write $`\lesssim`$ for an upper bound with a factor $`H^{o(1)}`$, and $`\asymp_*`$ for two such bounds in opposite directions. All occurrences are uniform on their indicated families.

## 1. Proposition

Use at most $`N`$ distinct positive integers $`x\asymp_* NH`$ and weights $`|f_x|\lesssim1`$. Require $`(x,b)\lesssim1`$. Assume for some fixed $`\epsilon>0`$

```math
\begin{aligned}
  \max_{a\bmod b}\#\{x:x\equiv a\bmod b\} &\le N^{1-\epsilon},\\
  \sup_{g\ge1}\#\{x:x\in g[1,N^{1+\epsilon}]\} &\le N^{1-\epsilon}.
\end{aligned} \tag{1}
```

All progressions and steps here are integral. Define

```math
\begin{aligned}
  F(s)&=N^{-1}\sum_x f_x e(xs),\\
  G(\theta)&=\sum_{m\ge1}\psi(m/H)c(m) F(m\theta),\\
  A(t)^2&=\sum_{j\in J(t)}|G((t+j)/b)|^2.
\end{aligned} \tag{2}
```

Use a smooth function supported in $`[H^{-o(1)},H^{o(1)}]`$ with all fixed derivatives $`\lesssim1`$. Write $`c(m)=c_0((m,b))`$ with $`|c_0|\lesssim1`$, supported on gcd values $`\lesssim1`$. More generally allow any subpower linear combination of divisibility tests $`1_{h\mid m}`$, with all coefficients $`\lesssim1`$ and the resulting weight still supported on $`(m,b)\lesssim1`$. Here the number of terms must be subpower.

The lift set $`J(t)`$ is any measurable selection of residues $`j\bmod b`$ such that

```math
|G((t+j)/b)|\lesssim |G_Y((t+j)/b)|.
```

Here $`G_Y`$ has the same form with its own weights, functions and at most $`N`$ distinct positive labels $`y\lesssim NH`$. Require $`(x,y)\lesssim1`$ for all pairs of the two lists. There is no lower size condition on $`y`$.

For a third list of distinct positive integers $`z\asymp_* N`$ use arbitrary weights $`|h_z|\lesssim1`$ and a smooth function $`\phi`$ with the same conditions as $`\psi`$. Define the scalar sum

```math
V(t)=N^{-1}\sum_z h_z\sum_{p\ge1}\phi(p/H)e(p z t).
\tag{3}
```

The index $`p`$ runs over positive integers.

**Proposition.** Let $`T`$ be a measurable set with $`NH|T|\lesssim H^2`$. Assume each $`t\in T`$ satisfies at least one of

```math
\begin{aligned}
  |V(t)|&\gtrsim1,\\
  t&=a/q+u/(NH),\quad q\max(1,|u|)\lesssim H.
\end{aligned} \tag{4}
```

Here and below $`a/q`$ is reduced. Then

```math
NH\int_T A^2\ll H^{3-\eta} \tag{5}
```

for some fixed $`\eta>0`$. The conclusion permits simultaneous sign reversal of the multipliers in either sum by conjugating the weights. The fixed power in (5) is uniform by subsequence contradiction when $`\nu`$ stays in a compact subinterval of $`(14/5,\infty)`$ and the structural gap $`\epsilon`$ stays bounded below.

## 2. Sampling

Suppose instead the left side of (5) is $`\gtrsim H^3`$. The integral over the entire circle has upper bound $`\lesssim H^3`$. Indeed

```math
\int |G|^2\lesssim H/N
```

by Parseval since nonzero products $`mx`$ have subpower many representations. For the upper estimates only, use all lifts. The frequencies in $`t`$ for each lift are $`O(NH^{1+o(1)})`$.

Partition the circle into cells of length comparable to $`1/(NH)`$. By the one-dimensional Sobolev inequality on each cell,

```math
\sum_{\mathrm{cells}}\sup A^2\lesssim H^3. \tag{6}
```

For detail use the mean square plus the squared cell length times the mean square of the derivative on each lift, then sum. The derivative term costs only a subpower by the same Parseval argument with an extra factor $`2\pi i m x/b`$ in each term. In particular any dyadic subdivision of cells or comparable level sets below can discard a fixed fraction at each of boundedly many stages.

Keep one of the alternatives in (4), comparable values $`A\asymp A_0`$, and comparable measures within the cells, each time retaining the lower bound up to subpowers. There are logarithmically many scales needed since $`NH`$, the supremum bounds and number of cells are polynomial. By (6) the retained relative measures in these cells are $`\gtrsim1`$. All lower bounds keep the indicated lift restrictions. Use separated cells by taking a constant fraction. Select one representative point $`t`$ from each retained portion. Write $`\mathcal T`$ for this set, $`K=|\mathcal T|`$. Thus

```math
K\lesssim H^2,\qquad K A_0^2\asymp_* H^3,\qquad
\|t-t'\|\gtrsim 1/(NH)\quad(t\ne t'). \tag{7}
```

When rational approximations are assigned to any subset of these points, each assignment with $`|u|\le U`$, $`U\ge1`$, remains valid with $`|u|\le U+O(1)`$ on the retained portion of the same cell. All portions assigned in this manner retain their original conditions on $`A`$ and (4).

Divide the output circle into $`N`$ bins. For $`s`$ in a bin define

```math
B(s)^2=\sum_{j\bmod b}|F((s+j)/b)|^2.
```

Then

```math
\sum_{\mathrm{bins}}\sup B^2\lesssim H,\qquad
  \sup B^2\lesssim H N^{-\epsilon}. \tag{8}
```

The first bound is the same Sobolev estimate, using $`\int|F|^2\lesssim1/N`$ and the frequency bound for $`F`$. For the second use orthogonality modulo $`b`$ and the first condition of (1). Since multiplication by $`m`$ in (2) has subpower fibers modulo $`b`$, the triangle inequality gives at each representative

```math
A(t)\lesssim\sum_m B(mt).
```

After dyadic choices and restricting to $`\gtrsim K`$ representatives, each of them has a set of $`L`$ multipliers $`m\asymp_* H`$ with $`B(mt)\gtrsim A_0/L`$. By (7) and (8), $`L`$ is at least a fixed positive power of $`H`$. All the corresponding $`mt`$ lie in a set $`E`$ of bins with

```math
J=|E|\lesssim K L^2/H^2. \tag{9}
```

## 3. The two inputs

We use two elementary counting conclusions proved in [Rows](rows.md) and [Directions](directions.md), and a spectral estimate in [Rational sampling](rational.md#1-two-estimates). We describe the exact role of rational assignments.

Write

```math
n_q(U)=\#\{t\in\mathcal T:\ t=a/q+u/(NH),\ |u|\le U\},
  \qquad U\ge1.
```

When needed use $`U/2<|u|\le U`$ instead for $`U>2`$, and call this a band. Use dyadic $`q`$ throughout. Write $`P\asymp q U`$, $`P\lesssim H^2`$.

First, on a band with $`P\ge H^{1+\lambda}`$ for any fixed $`\lambda>0`$, all representatives have $`|V(t)|\gtrsim1`$ on their retained portions. Indeed another reduced approximation with $`q'\max(1,|u'|)\lesssim H`$ would have to coincide by rational separation, since $`P H\lesssim H^3\ll NH`$. For the same fraction the two offset bounds are incompatible. By the first rational estimate, on this band each denominator has at most

```math
H P^{3/8} H^{o(1)} \tag{10}
```

representatives. Second, by the other rational estimate no set of $`\lesssim K^2/P^2`$ denominators in a band as above can account for $`\gtrsim K`$ representatives. This second assertion includes all $`P\lesssim H^2`$.

Here is a consequence used to control multiplicities. Remove $`o(K)`$ representatives so that, for some fixed $`c>0`$ and every dyadic $`q,U`$,

```math
\sum_{q\ {\mathrm{in\ band}}} n_q(U)^2
  \ll P^2 H^{-c} \tag{11}
```

for $`P\lesssim H^2`$. For this assertion ignore bands where the actual offset is smaller, using $`|u|\le U`$ by summation at the end. All ranges with subpower slack can be chosen in advance in the following use, taking a sufficiently large subpower factor.

To see (11), at comparable $`q,U`$ the total occupancy over reduced fractions is at most

```math
O\big(K(1+P^2/(NH))\big)
```

by separation. When $`P^2\ge NH`$ use (10) to see that the squared occupancy sum divided by $`P^2`$ is $`\lesssim K P^{3/8}/N`$, saving a fixed power by $`\nu>14/5`$. When $`P^2<NH`$, for some fixed small $`\gamma>0`$ the largest $`\lfloor H^\gamma K^2/P^2\rfloor`$ occupancies use only $`O(K H^{-\gamma})`$ representatives. Otherwise take a sequence $`\gamma\downarrow0`$ contradicting the second rational estimate, using also bounded overlap. Delete these points. The largest remaining occupancy is $`O(P^2/(K H^\gamma))`$ by the total count, even when the integer part was zero. This proves (11) for actual dyadic bands. Combining by Cauchy over logarithmically many offsets gives the claimed version. The deletions leave (9) on $`\gtrsim K`$ representatives.

By [Rows §1](rows.md#1-proposition), (7), (9) on this surviving set contradict (11). This completes the proof of the proposition.
