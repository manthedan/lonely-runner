# Determinants of three simultaneous hits

[Main results and proof index](README.md)

We prove an upper bound for the part of the triple score on which a determinant vector does not vanish. The coefficient box supplies the integer variables for a Fourier estimate. The argument on the nonzero levels differs in dimension two and in higher dimensions.

## 1. Setup and estimate

Fix $`d\ge2`$. Let $`n`$ be a primitive integer vector in dimension $`d`$, $`L=(L_1,\ldots,L_d)`$ a vector of positive integer half-lengths and

```math
\prod_j L_j=NK,\qquad \max_j |n_j| L_j=NH,\qquad
H\to\infty,\qquad K=H^{o(1)}.
```

Here both $`K`$ and $`1/K`$ have subpower growth in $`H`$. Multiplication and division by $`L`$ in vector expressions are componentwise. Use at most $`N`$ distinct positive integer speeds $`v=n\cdot b_v`$ with $`b_v`$ integral and $`|(b_v)_j|\le L_j`$. Write

```math
\alpha=nL/(NH),\qquad x_v=b_v/L,\qquad u_v=v/(NH)=\alpha\cdot x_v,
  \qquad \Lambda=\{\nu\in\mathbb Z^d:n\cdot\nu=0\}.
```

Use Euclidean length $`|\cdot|`$ unless otherwise indicated. In particular $`\|\alpha\|_\infty=1`$ and $`u_v\le d`$.

Use either set of assumptions below.

* In dimension two write $`L=(I,J)`$ with $`I\le J`$. Assume $`J\ge H^{4-o(1)}`$ and the first coordinate of every label is nonzero. Reflect the axes to take $`n=(A,B)`$ with $`A,B>0`$. In fact if one entry were zero the other would have magnitude one, giving $`H\le K`$.
* In dimension $`d\ge3`$ assume every side is at least $`H^{4-o(1)}`$ and

```math
\min_{0\ne\nu\in\Lambda}|\nu/L|\ge H^\sigma
```

for some fixed $`0<\sigma<1/(4d)`$.

These assumptions ensure unique coordinates for all sufficiently large $`H`$. Indeed the planar scaled kernel has generator $`(B/I,-A/J)`$ of sup norm $`H/K`$.

Time $`t`$ is uniform modulo one. At a hit $`|tv-m_v|\le 1/N`$ use the center $`m_v/v`$ near the chosen lift of $`t`$. For three hits write $`v=(v_1,v_2,v_3)`$, $`m=(m_{v_i})_i`$, $`b_i=b_{v_i}`$, $`x_i=x_{v_i}`$ and $`u=(u_{v_i})_i`$. Put

```math
g=\gcd(v_1,v_2,v_3),\qquad R=H/g,\qquad
h=(v/g)\times m,\qquad \nu=\sum_{i=1}^3 h_i b_i\in\Lambda.
```

These quantities do not depend on the time lift. The hit is **transverse** if $`\nu\ne0`$.

**Transverse estimate.** We may first discard $`o(N)`$ labels as in §2. On the remaining set or any further subset $`V`$, give ordered triples of simultaneous hits at three distinct centers measurable scores in $`[0,1]`$. Suppose that at any time and at each fixed pair of hits in specified positions the load, meaning the sum of scores over the third hit, is at most $`H^{o(1)}`$ uniformly. Then

```math
\mathbb E\sum_{\text{transverse hits}}\text{score}
  \le (2|V|/N)^3+o(1). \tag{1}
```

## 2. Divisors and exceptional pairs

For every $`a\le H^4`$ there are at most $`NH^{o(1)}/a`$ label multiples of $`a`$. In dimension at least three, use full residue boxes. Primitivity gives a fraction $`1/a`$ in each and rounding the sides out to multiples of $`a`$ costs a factor $`H^{o(1)}`$. In dimension two, $`l=\gcd(B,a)`$ must divide the nonzero short coordinate $`i`$. This gives at most $`2I/l`$ choices. The second coordinate then lies in one residue class modulo $`a/l`$, as required.

Write $`\tau_{\le X}(v)`$ and $`\omega_{\le X}(v)`$ for the number of positive divisors and of distinct prime divisors through $`X`$, respectively. On discarding $`o(N)`$ labels we have uniformly

```math
\tau_{\le H^4}(v)=H^{o(1)},\qquad \omega_{\le H^4}(v)=o(\log H).
\tag{2}
```

Indeed the mean of the first count with denominator $`N`$ is $`H^{o(1)}`$ by summing the multiple bound. For the second, for fixed $`z>1`$ expand over squarefree divisors to obtain

```math
\frac1N\sum_{v\le dNH} z^{\omega_{\le H^4}(v)}
  \le dH\prod_{p\le H^4}(1+(z-1)/p)\le H(\log H)^{O_{d,z}(1)}
```

by the prime reciprocal sum. Apply Markov at each fixed tolerance, choosing $`z`$ large enough, then decrease the tolerance sufficiently slowly. In dimension two also require $`\tau_{\le H^4}(|i|)=H^{o(1)}`$ on short coordinates. This follows by the same first-moment argument since $`i\ne0`$.

Fix any sufficiently small constant $`\rho>0`$ as specified in each comparison below and write $`r=H^{-\rho}`$. With at most $`N^2H^{-\rho/2+o(1)}`$ exceptional ordered pairs we can impose

```math
u_v,u_w\ge r,\qquad \gcd(v,w)\le H^\rho,\qquad
|\det(x_v^{[2]},x_w^{[2]})|\ge r, \tag{3}
```

where $`x^{[2]}`$ consists of the first two scalar coordinates.

Indeed the velocity cut in dimension at least three follows by varying a coordinate with $`|\alpha_j|=1`$. In the plane, if $`\alpha_2\ge\sqrt r`$ count a strip in the second coordinate. Otherwise $`\alpha_1=1`$ and the first coordinate must have $`0<|i|\le2I\sqrt r`$. For the determinant cut, the planar points with $`0<|i|<I\sqrt r`$ form a fraction $`O(\sqrt r)`$ of the box. On the others the determinant condition excludes at most $`O(\sqrt r J+1)`$ choices of the opposite long coordinate. In higher dimensions vary one of the first two coordinates in the same way, allowing $`i=0`$ at cost $`O_d(NK/L_1)`$ labels. Finally sum the squared counts of multiples above $`H^\rho`$, using the bound at the start of this section through $`H^4`$ and the trivial $`dNH/a`$ above, which gives $`O_d(N^2 H^{-2})`$ in the latter range.

## 3. The multiplier cuts

For any two hits at distinct centers the displacement $`v m_w-wm_v`$ is a nonzero multiple of $`D=\gcd(v,w)`$ of absolute value at most $`(v+w)/N`$. Each such multiple has $`D`$ choices of the pair of centers modulo common integral translation, of overlap at most $`2/(N\max(v,w))`$ each. Thus the total probability is $`O(N^{-2})`$. The pointwise load permits the pair exclusions (3) with loss $`o(1)`$. Also discard absolute displacements below $`H r^2`$. This costs $`O(r/N^2)`$ per pair before the pointwise load since the speeds are at least $`r NH`$.

It follows that $`g\le H^\rho`$ and

```math
r^2 R\le |h_i|\le 2d R. \tag{4}
```

Let $`m_0=\gcd(h_1,h_2,h_3)`$ and $`t=h/m_0`$ here, using $`t`$ for a multiplier vector when time is not involved. For any fixed $`\zeta>\rho`$ we can require

```math
\gcd(t_i,t_j)\le H^\zeta\qquad(i\ne j) \tag{5}
```

at cost $`o(1)`$ in (1). Indeed $`a=\gcd(t_i,t_j)`$ divides $`v_k`$ at the remaining position by $`t\cdot v=0`$ and primitivity. It divides the displacement of the pair $`v_j,v_k`$, equal up to sign to $`g h_i`$. For this pair, counting nonzero multiples of $`a`$ gives probability $`O(H^\rho/(a N^2))`$ under the pair gcd restriction. Sum over the $`H^{o(1)}`$ divisors of $`v_k`$ through $`2dH`$ by (2), and over pairs, using the load bound.

## 4. Determinant formula and support weights

The contribution of a fixed $`h`$ with $`v\cdot h=0`$ to the probability of a triple hit is exactly

```math
\frac{\mathcal K_u(h/R)}{N^2R},\qquad
\mathcal K_u(a)=\int_{\mathbb R}\mathbf1_{[-1,1]^3}
  \left(\frac{u\times a}{|u|^2}+s u\right)\,ds. \tag{6}
```

Indeed $`v/g`$ is primitive. Taking integral $`z`$ with $`z\cdot(v/g)=1`$ shows that $`m=h\times z`$ works, and the solutions form one class modulo $`v/g`$. The $`g`$ classes modulo $`v`$ each have parameter speed $`N^2H`$ for the error vector $`N(tv-m)`$ on the indicated line. Summing over time lifts gives (6). On a bounded region with $`u_i\ge r/2`$ the kernel is $`O_d(r^{-1})`$ and varies by $`O_d(r^{10})`$ on cells of diameter $`O_d(r^{20})`$ in $`(u,a)`$. Its defining length is the positive part of a difference of endpoint extrema, with endpoints

```math
\frac{\pm1-(u\times a)_i/|u|^2}{u_i}.
```

The endpoint derivatives are $`O_d(r^{-6})`$ there.

To impose the speed gcd $`g`$ with separated weights, require $`g\mid v_i`$ in all three positions. At each prime $`p\le H^4`$ choose three bits uniformly from $`000,011,101,110`$, independently across primes. At position $`i`$ multiply by twice its bit for every such prime dividing $`v_i/g`$. Each weight is $`H^{o(1)}`$ by (2). Averaging the product imposes exactly

```math
g\mid G,\qquad G=\gcd(v_1,v_2,v_3),\qquad
p\mid G/g\ \Longrightarrow\ p> H^4. \tag{7}
```

In fact each pair of bits is independent and no outcome supports all three. Every fixed set of bit choices already satisfies (7) on the product of the three supports. We can include the extra triples with $`G>H^4`$ for an upper bound on the discrete side. Each triple admits at most one candidate $`g\le H^\rho`$. We account for the extra triples on the main term side in the respective comparisons.

The proof continues in the [planar comparison](plane.md) and the [higher-dimensional comparison](higher.md). Both use the [Fourier estimates](fourier.md).
