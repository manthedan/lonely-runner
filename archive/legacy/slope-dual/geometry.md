# One pair and its dual lattice

[Main results and proof index](README.md)

Use [Theorem 2](README.md#2-the-small-window-estimate). The dimension of the full lattice is $`s=d+1`$. Put

```math
\delta=q^{-1/(2d)},\qquad \alpha<1/(100s),\qquad \alpha>0.
```

In dimensions $`d\ge3`$ require also $`10\alpha<\rho`$. We work first at fixed sufficiently large $`q`$ with $`N\to\infty`$, then let $`q\to\infty`$. Measure pair mass with the $`q^2`$ factor in (2). By the [distinct-center bound](../progressions/coincidence.md), each ordered pair of labels costs at most $`4/N^2`$. Thus discard the exceptional pairs of the gcd hypothesis.

## 1. A central relation is expensive

The following cut holds outside vanishing pair mass at each fixed $`q`$. Use any ball of fixed radius $`T`$, allowed to depend on $`q`$. We can exclude every nonzero point

```math
h=(Bj,qN(z t-n)),\qquad z=b j,
```

of $`\mathcal L(t)`$ in that ball for which there is a relation

```math
A v+B' w=F z,\qquad
F\ne0,\quad |A|,|B'|,|F|\le X^{1/2}. \tag{1}
```

Here and below integer coefficients are understood.

Indeed, in this ball the origin eventually is the only point with $`z=0`$. Also the $`z`$ determine the $`j`$ by the kernel assumption. Positive and negative labels may be identified. The possible absolute labels are covered by boundedly many integer progressions of bounded rank and volume $`O_T(N)`$ by [the lattice window observation](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges). A structural center coincident with either sparse center costs $`o(1)`$ by [the coincidence part of that lemma](../progressions/coincidence.md) and the count cap. Its sparsity hypothesis follows from the [energy equivalence](../progressions/README.md#1-separating-the-speeds).

On the remaining triples all three centers differ. At the hit, any relation (1) is also a relation on the three hit numerators, using one common time lift. Their combination is integral of absolute value $`O_{q,T}(X^{1/2}/N)=o(1)`$. Thus $`AB'\ne0`$ and the primitive normal given by the cross product of the label and numerator rows has height at most $`X^{1/2}`$. This has vanishing mass by [Three edges and one progression, Theorem 2](../slope-path/README.md#1-statements), with a fixed exponent margin since $`\mu>1`$. For the scoring rule select one participating structural point per pair at each time, by a measurable periodic choice. At any pair of labels the completion count is bounded by $`\max(1,K)`$ by the sparse count cap. The two sparse positions have size $`N^{\mu+o(1)}`$ in magnitude, their gcd is at most $`N^{o(1)}`$, and the structural labels are at most $`TM`$. This checks the hypotheses. In particular (1) can be excluded simultaneously for all the specified points by the single-witness choice.

## 2. Many small dual points

On $`S_q(R)`$ choose a shortest primitive $`h`$ of $`\mathcal L(t)`$, with a measurable choice of sign. We can require $`\|h\|\ge\varepsilon`$ at cost $`O_K(\varepsilon^s)`$ in upper limiting mass, with $`\varepsilon>0`$ fixed. We can also require the following property at cost tending to zero in the prescribed limits.

For any fixed $`c_0>0`$, among vectors of $`\mathcal L(t)^*`$ in $`h^\perp`$ of norm at most $`c_0\delta`$ there are

```math
\gg_{R,c_0} q\delta^d \tag{2}
```

nonzero ones **outside any two proper linear subspaces** of $`h^\perp`$. In particular they span $`h^\perp`$. The property holds simultaneously over these choices of subspaces.

Here is the justification. At fixed $`q`$ the mass with cap is bounded by $`K q^2`$ times the first moment of $`A_q`$ on the indicated lattice event. In the $`N`$ limit this first moment is at most $`2/q`$ times the corresponding Haar probability by [first-moment independence](../progressions/external.md), with vertical scaling by $`q`$. One may use continuity sets or continuous upper approximations. In particular use a lower bound on the projected shortest length or an upper bound on a successive minimum whose endpoints are continuity points. Compact exhaustion is valid by the first-moment identity, or by Cauchy–Schwarz using the bounded second moment of $`A_q`$ and ordinary Haar convergence.

For the scaled lattice of determinant $`q`$, the primitive intensity is a fixed constant times $`1/q`$. This proves the small-length cut. Conditional on a primitive point $`h`$ in the annulus, the orthogonal projection of the lattice to $`h^\perp`$ has covolume $`q/\|h\|`$ and Haar shape by the [primitive incidence fiber](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). Indeed the linear stabilizer acts by the full special linear group on the quotient. Its dual in this hyperplane is $`\mathcal L(t)^*\cap h^\perp`$, of covolume $`\|h\|/q`$. Its largest successive minimum is at most a sufficiently small dimension-dependent multiple of $`c_0\delta`$ except with conditional probability $`o_q(1)`$ uniformly in the annulus, since $`q^{1/d}\delta\to\infty`$ and normalized Haar probability is tight. Integration over the primitive points therefore gives failure probability $`o_q(1/q)`$.

In a reduced basis of the orthogonal dual, with lengths comparable to the successive minima, take a centered integer box of side lengths comparable to $`c_0\delta`$ divided by those lengths, chosen small enough in fixed factors to fit in the ball. Such bases and the product and coordinate comparisons used below follow from [basis reduction and cofactors](../slope-radial/local.md#4-dual-coordinates). The box contains $`\gg_{R,c_0}q\delta^d`$ points by its covolume, with every integer side having at least ten entries by choice of the minimum threshold. Any proper subspace takes at most a tenth by projection. This proves (2).

## 3. Displacements and common lifts

Use $`v>w`$ by symmetry and put

```math
r=(v,w),\quad a=v/r,\quad c=w/r,\quad H=a/(qN),\qquad
D=c m_v-a m_w.
```

Then $`H\asymp X/(qr)`$, $`r\le X^{o(1)}`$, $`0<|D|\le2H`$. For fixed $`D`$ there are $`r`$ lifts of the center $`m_v/v`$ modulo one, given by

```math
c m_v\equiv D\pmod a.
```

Each lift costs at most $`2q/(Nv)`$ in normalized mass by the interval at $`v`$. Thus it suffices to count retained lifts with weight $`1/(rH)`$ per label pair and average with factor $`2/N^2`$. Drop $`|D|<\varepsilon H`$ at cost $`O(\varepsilon)`$ and reverse signs to use positive $`D`$.

Write

```math
D=P E,\qquad P=\prod_{p\mid r}p^{\nu_p(D)},\qquad (E,r)=1.
```

We may take $`P=X^{o(1)}`$. Indeed over integers $`1\le D\le2H`$ the average $`\log P`$ is at most $`\sum_{p\mid r}(\log p)/(p-1)\le\log r=o(\log X)`$, and we use Markov with a slowly decreasing exponent. For fixed $`P`$, take the $`r`$ choices

```math
c s_0\equiv P\pmod a,\qquad
\theta=s_0/v,\quad s_0\bmod v.
```

For each permitted $`E`$ multiplication by $`E`$ sends these bijectively onto the $`r`$ lifts,

```math
m_v/v=E\theta\bmod1.
```

The differences of the $`s_0`$ are multiples of $`a`$ and multiplication by $`E`$ is a unit on this group of order $`r`$. This requires no coprimality with $`a`$.

## 4. A lattice for all the multipliers

Put $`U=a/P`$, $`J=U/N=qH/P`$ and

```math
\begin{aligned}
  \Gamma&=\{(Bj,U(z\theta-n)): j\in\mathbb Z^d,\ n\in\mathbb Z,\ z=bj\},\\
  \Gamma^*&=\{(B^{-\top}(u-y b^\top\theta),y/U):
    u\in\mathbb Z^d,\ y\in\mathbb Z\}.
\end{aligned}
```

They have covolumes $`J`$ and $`1/J`$. More generally, for $`e\mid E`$ with $`e\le X^{3\alpha}`$ use $`\Gamma_e`$ with $`\theta,U`$ replaced by $`e\theta,U/e`$. Thus $`\Gamma_1=\Gamma`$ and $`\Gamma_e^*`$ is the sublattice with $`e\mid y`$. The vertical integer there is $`y'=y/e`$.

There is a real isomorphism $`D_t`$, independent of $`e`$, sending $`\Gamma_e`$ **into** $`\mathcal L(t)`$. Multiply the vertical coordinate by $`D/H=qN E/U`$, then add $`qN(t-E\theta)a_* x`$ to it at horizontal coordinate $`x`$, using a lift of $`t`$ within $`1/(qNv)`$ of $`E\theta`$. The image has vertical coordinate $`qN(z t-(E/e)n)`$. Both operator norms of the isomorphism and its inverse are bounded in terms of $`C,\varepsilon`$. Its transpose sends $`\mathcal L(t)^*`$ into $`\Gamma_e^*`$ with

```math
y=E\ell,\qquad y'=(E/e)\ell, \tag{3}
```

where $`\ell`$ is the integer giving the actual vertical coordinate $`\ell/(qN)`$. Choose $`c_0`$ in (2) so that the transpose sends that ball into the ball of radius $`\delta`$.

A vector of $`\Gamma_e`$ of norm $`T`$ gives a relation

```math
rP e z=A v+B' w,\qquad |A|+|B'|\ll_C rP e T. \tag{4}
```

Indeed $`x=e s_0 z-nv`$ has $`|x|\le r P e T`$, and $`c x\equiv P e z\bmod a`$. Write $`P e z=A a+x c`$ and use $`|z|\le MT`$ to bound $`A`$.

We use two consequences simultaneously over these $`e`$.

* The shortest length of $`\Gamma_e`$ tends to infinity on the retained occurrences, in the sense that we may require any fixed lower bound depending on $`q`$. For bounded $`T`$ use the map $`D_t`$, (4) and the cut (1) in a fixed enlarged ball. No union over divisors is required.
* No nonzero $`\Gamma_e`$ vector of length at most $`X^{3\alpha}`$ can have image on the line of $`h`$. Otherwise the image is an integral multiple of $`h`$ with multiplier $`O_{C,\varepsilon}(X^{3\alpha})`$, since $`h`$ is primitive with norm at least $`\varepsilon`$. Apply (4) and multiply the coefficient of $`z`$ by that multiplier to get (1) for $`h`$. All three coefficients are $`O_{C,\varepsilon}(rP X^{9\alpha})<X^{1/2}`$ eventually.

In this argument a fixed lower bound, or a fixed enlarged ball, is always chosen before taking the $`N`$ limit at the given $`q`$.
