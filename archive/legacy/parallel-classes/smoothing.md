# Averaging both progression coefficients

[Main results and proof index](README.md)

[Incidence problem](README.md#1-incidences) · [Choosing a family](family.md)

## 1. The frequency count

We give a necessary inequality allowing extra points. As in the [incidence lemma](README.md#1-incidences), each member $`L`$ of $`\mathcal L`$ is an index-$`p`$ sublattice of a planar lattice $`\Lambda`$, for some prime $`p\asymp_*P`$. Assume

```math
\begin{gathered}
d=\det\Lambda\asymp_*P^{-1-\Omega},\qquad |\mathcal L|\asymp_*P^J,\qquad
J\ge1,\qquad 0<a\le\Omega<2/3,\qquad \eta\ge0,\\
\zeta=\Omega-a<a/2,\qquad \lambda=J-a-\eta>0.
\end{gathered}
```

Let $`X\subset\Lambda\cap[-1,1]^2`$ consist of primitive vectors with no two proportional. Suppose

```math
|X|\lesssim P^{2a+\eta},\qquad |L\cap X|\gtrsim P^a
  \quad(L\in\mathcal L).
```

Use the torus $`G=\mathbb R^2/\Lambda^*`$ of frequencies of $`\Lambda`$. Its Haar **probability** measure is $`d`$ times Lebesgue measure on a fundamental region, and all norms below use this probability. Fix an even nonnegative Schwartz function $`\Phi`$ on the plane, at least one on $`[-1,1]^2`$, with Fourier support in $`[-1,1]^2`$. One can take a squared absolute inverse transform as in [the earlier frequency argument](../dual-triples/dual.md#1-a-lattice-in-dimension-four). Put

```math
m_L(\xi)=\sum_{z\in L^*\setminus\Lambda^*}\Phi(z-\xi),\qquad
m=\sum_{L\in\mathcal L}m_L.
```

In this display the full periodic collection is used. In particular $`m`$ is well defined on $`G`$.

We have

```math
\|m\|_\infty\lesssim P^{a+2\eta}. \tag{1}
```

Indeed every dual point occurring determines $`L`$ as the kernel of its character on $`\Lambda`$. In any square of side $`1/10`$, a given $`x\in X`$ accounts for at most one line $`z\cdot x=n`$ with $`n`$ integral. Each dual point there is on $`\gtrsim P^a`$ such lines. Applying [the real incidence bound](../dual-triples/dual.md#4-incidences-for-the-third-frequency) with $`\lesssim P^{2a+\eta}`$ lines gives $`\lesssim P^{a+2\eta}`$ points. Sum over squares using decay.

We claim

```math
\begin{aligned}
  P^{3J-\zeta-2\eta}
  &\lesssim P^{2J-1+\Omega+2a+\eta+\zeta}\\
  &\qquad +P^{2\Omega+2\zeta+a+\eta/2}
    \left(\|m\|_2^2+P^{-\zeta}\|m\|_4^2\right).
\end{aligned} \tag{2}
```

We prove this through §5. In particular, a contradiction follows if

```math
\begin{aligned}
  J+1-3\Omega-3\eta&>0,\\
  \|m\|_2^2+P^{-\zeta}\|m\|_4^2
  &\lesssim P^{2(J-\Omega)+J+2a-3\Omega-5\eta/2-\epsilon}
\end{aligned} \tag{3}
```

for some fixed $`\epsilon>0`$.

## 2. Records

Since two distinct points lie together in at most one member of $`\mathcal L`$, we first select incidence-rich targets. The uniqueness follows because two different members have intersection of determinant $`\asymp_*P^{1-\Omega}`$ by the index computation for [two sublattices](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions). This precludes independent points of the square. Discard points in fewer than a sufficiently small subpower fraction of $`P^\lambda`$ members, losing a negligible fraction of all incidences by the upper bound for $`|X|`$. Keeping only targets $`T\in\mathcal L`$ having $`\gtrsim P^a`$ remaining points preserves $`\gtrsim P^{J+a}`$ incidences. Write $`A_T`$ for the remaining points in $`T`$. Each has $`\gtrsim P^\lambda`$ choices of a member of the original family through it.

Choose an integer $`B\ge1`$ of size $`\asymp_*P^\zeta`$ with a sufficiently large subpower factor. In reduced coordinates for each target we have a box of side parameters $`I\ge I'\ge1`$, with $`V=II'\lesssim P^\Omega`$ and $`I\gtrsim P^{a/2}`$. In particular $`I/B`$ grows by a power. For $`B\le t_2\le2B`$ there are $`O(C)`$ classes modulo $`t_2T`$ in $`A_T`$, with $`C=B\min(B,I')`$. Thus by Cauchy–Schwarz there are $`\gtrsim B|A_T|^2/C`$ choices in total of $`t_2`$ and distinct

```math
x_1,x_2\in A_T,\qquad x_2=x_1+t_2 h,\quad h\in T.
```

The diagonal is negligible since $`C/|A_T|`$ saves a power. The steps lie in a box with $`O(V/C)`$ points. By [the third point argument](../dual-triples/adjacent.md#3-a-third-point), all but $`O(|A_T|V/C)`$ choices admit $`x_3=x_1+t_3h\in A_T`$ with $`|t_3|\le2B`$, $`t_3\notin\{0,t_2\}`$. Indeed failure fixes $`t_2`$ from $`x_1,h`$. Take the subpower factor in $`B`$ large enough to make the loss negligible, uniformly over the targets, using $`V/|A_T|\lesssim P^\zeta`$.

Choose one such third point. Choose $`L_i`$ through $`x_i`$ independently for $`i=1,2`$. The records

```math
(t_2,t_3,L_1,L_2,x_3,h)
```

recover $`x_1,x_2`$ and hence $`T`$. By summing over targets they therefore number at least

```math
\gtrsim \sum_T |A_T|^2 P^{2\lambda}/B
\gtrsim P^{3J-\zeta-2\eta}. \tag{4}
```

## 3. Fourier expansion in the step

For fixed $`t_2,t_3`$ put $`b=t_2`$ and $`c=t_3`$. We count all $`x\in X`$ and $`h\in\Lambda`$ with $`\|h\|_\infty\le 2/B`$ such that

```math
x-ch\in L_1,\qquad x+(b-c)h\in L_2.
```

The variable $`x`$ represents $`x_3`$. Define

```math
F(\xi)=\sum_{x\in X}\exp(2\pi i\xi\cdot x),
  \qquad \|F\|_2=|X|^{1/2}.
```

Expand the two sublattice indicators by character orthogonality, each with coefficient $`1/p_i`$ at $`z_i\in L_i^*/\Lambda^*`$. Majorize the step condition by $`\Psi(Bh)`$ with $`\Psi`$ a nonnegative Schwartz function at least one on $`[-2,2]^2`$ and Fourier support in $`[-1,1]^2`$. Poisson summation in the step, as in [the earlier calculation](../dual-triples/dual.md#1-a-lattice-in-dimension-four), bounds the count up to subpowers by

```math
\frac{1}{P^2 d B^2}\sum_{z_1,z_2}|F(z_1+z_2)|
\sum_{\ell\in\Lambda^*}
1_{\{\|-c z_1+(b-c)z_2-\ell\|_\infty\le B\}}. \tag{5}
```

For the inner sum use any representatives in the plane. Neither the expansion nor this bound requires the two indices to differ.

For $`z_1=0`$, all vectors $`(b-c)z_2-\ell`$ are distinct in $`L_2^*`$ since $`b-c`$ is a unit modulo $`p_2`$. Their count in the square is $`\lesssim B`$ by [the dual spacing and area argument](../dual-triples/dual.md#2-missing-frequencies), using $`p_2d\asymp_* P^{-\Omega}`$ and $`B\lesssim P^\Omega`$. The same reasoning applies for $`z_2=0`$ since $`c\ne0`$. Using $`|F|\le|X|`$ and summing over $`\lesssim B^2 P^{2J}`$ choices of coefficients and lattices gives the first term in (2).

## 4. Averaging on the torus

For $`b\in[B,2B]`$ and nonzero $`r`$ with $`|r|\le4B`$ define

```math
U_{b,r}\phi(\xi)=\frac{1}{b^2}\sum_{\theta\in G:\ b\theta=r\xi}\phi(\theta),
  \qquad U=\frac1{B^2}\sum_{b,r}U_{b,r}.
```

The following estimate uses both variables. If the trigonometric polynomial $`\phi`$ has its frequencies in $`\Lambda\cap[-2,2]^2`$, then

```math
\|U\phi\|_2\lesssim
  \left|\int_G\phi\right|+B^{-1}\|\phi\|_2. \tag{6}
```

On a single character of frequency $`n\in\Lambda`$, the average over the $`b^2`$ solutions vanishes unless $`n=bk`$ with $`k\in\Lambda`$. In that case it gives the character at $`rk`$, including when $`r,b`$ have a common factor.

Off frequency zero each input therefore feeds at most $`\lesssim B`$ terms by the divisor bound for $`b`$, and each output receives at most $`\lesssim B`$ by the same bound on $`|r|`$. In fact all the input and output vectors have bounded norm. A nonzero bounded vector has a nonzero determinant with some $`x\in X`$, so any integer dividing the vector in $`\Lambda`$ divides a nonzero integer of size $`O(1/d)`$, the determinant divided by $`d`$. Thus the divisor bounds are uniform. Cauchy–Schwarz at each output, then summation and Parseval, give (6), with the frequency zero term treated separately.

## 5. Two nonzero frequencies

It remains to bound (5) summed over $`L_1,L_2,b,c`$ with both $`z_i`$ nonzero. Take a Schwartz function $`\psi`$ whose Fourier transform equals one on $`[-1,1]^2`$. Since each frequency of $`F`$ lies there, we have

```math
|F(z_1+z_2)|
  \le \int_{\mathbb R^2}|\psi(w)|\,|F(z_1+z_2+w)|\,dw.
```

For $`R=1,2,4,\ldots`$, use the majorant
$`|\psi(w)|\ll\sum_R R^{-20}1_{\{\|w\|_\infty\le R\}}`$.
On folding this integral onto $`G`$ the point $`\xi=z_1+z_2+w\bmod\Lambda^*`$ is integrated with Haar probability divided by $`d`$. We keep the sum over possible lifts $`w`$ of norm at most $`R`$.

For one such lift and an $`\ell`$ counted in (5), the vector

```math
u=\frac{-c z_1+(b-c)z_2-\ell}{b}
```

has norm at most one. Thus

```math
\theta=z_1+u+(b-c)w/b\bmod\Lambda^*
  \quad\text{satisfies}\quad b\theta=(b-c)\xi.
```

The point $`\theta`$ is within $`5R`$ of $`z_1`$ on the torus and $`\xi-\theta`$ is within $`5R`$ of $`z_2`$. For each $`z_1,z_2,\xi,\theta`$ there are $`O(R^2)`$ choices of $`w`$ by the lower bound $`1/2`$ on the spacing of $`\Lambda^*`$, from the two independent vectors in $`X`$. Once $`w`$ is fixed there are $`O(1)`$ choices of $`\ell`$, since changing $`\ell`$ at fixed $`\theta`$ changes $`u`$ by a vector of $`\Lambda^*`$.

Use $`m_R`$ defined as $`m`$ in §1 with $`\Phi(z)`$ replaced by $`\Phi(z/(5R))`$. The product $`m_R(\theta)m_R(\xi-\theta)`$ majorizes the number of pairs of residues within these distances, including all choices of $`L_1,L_2`$. Also

```math
\|m_R\|_j\ll R^2\|m\|_j,\qquad j=2,4.
```

Indeed subdividing the plane into unit squares bounds the enlarged bump by a positive sum of integer translates of the original bump with total coefficients $`O(R^2)`$ by Schwartz decay. Apply the triangle inequality after periodizing. The polynomial $`m_R^2`$ has frequencies in $`\Lambda\cap[-2,2]^2`$ by Fourier support.

For each $`b,c`$, summing the product over the $`b^2`$ possible $`\theta`$ gives at most

```math
\tfrac12 b^2 (U_{b,b-c}+U_{b,c})(m_R^2)(\xi),
```

since $`b(\xi-\theta)=c\xi`$. Both parameters $`c`$ and $`b-c`$ occur with multiplicity at most one each for fixed $`b`$. Summing over $`b,c`$ thus costs at most $`O(B^4) U(m_R^2)(\xi)`$. Substituting in (5), we obtain the upper bound

```math
\begin{aligned}
  &\lesssim \frac{B^2}{P^2d^2}
    \sum_R R^{-18}\int_G |F|\, U(m_R^2)\\
  &\lesssim \frac{B^2}{P^2d^2}
    \sum_R R^{-14}|X|^{1/2}
    \left(\|m\|_2^2+B^{-1}\|m\|_4^2\right).
\end{aligned}
```

The last line uses Cauchy–Schwarz and (6). It gives the second term in (2), proving the claim.
