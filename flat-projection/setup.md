# What a failure of uniformity implies

[Main results and proof index](README.md)

We use the [notation and hypotheses of the theorem](README.md#1-the-flat-projection-theorem). Suppose the variance does not tend to zero, working along a subsequence where it stays bounded below by a positive constant. Put

```math
a_v=v/\gcd(v,Q),\qquad b_v=Q/\gcd(v,Q).
```

We first select a band of speeds and introduce a probability law on incidences with that band.

## 1. One dyadic band and two random integers

Fix a nonempty band $`A\le v<2A`$ with $`A`$ a power of two. In this section all speed indices without further qualification lie in this band. Put

```math
M=\operatorname{lcm}_v a_v,\qquad c_v=M/a_v,\qquad D=MQ/A.
```

Then $`D/2<c_v b_v\le D`$.

Use independent random profinite integers $`x,k`$ with Haar law $`\mu`$. This means uniform residues at every fixed modulus, compatible under reduction. Divisibility has its ordinary meaning on residues. Conditional on $`d\mid x`$, the quotient $`x/d`$ is again a Haar integer, by taking residues modulo multiples of $`d`$. Define

```math
S(x)=\sum_{v:c_v\mid x}1/b_v,\qquad
G(x)=\Pr_k(\exists v:c_v\mid x,\ b_v\mid k),\qquad
m_0=\mathbb E_\mu S=\sum_v1/(b_v c_v).
```

These functions of $`x`$ depend only on its residue modulo $`M`$. We use $`G\le\min(1,S)`$.

At the projected point $`x/M`$ modulo one, $`S(x)`$ and $`G(x)`$ are the unweighted mean multiplicity and union probability of incidences in the band across all lifts, respectively. Indeed write this point in lowest terms as $`c/q`$. The condition $`q\mid a_v`$ means $`c_v\mid x`$. Each such speed requires $`qj+c\equiv0\bmod b_v`$ for a lift with index $`j\bmod Q`$. All these tests use one common uniform integer modulo the lcm of the relevant $`b_v`$, since $`q`$ is coprime to each.

The projected weight at this point from the band is at most $`G(x)`$ by the original bound of one at each center. Thus the contribution of this band to $`J`$ in [the combined projection estimate, §§1–2](../wide-grids/projection.md#1-two-bounds-for-the-projected-weights) is at most

```math
\frac{Q}{2NA} M\mathbb E_\mu G^2
  =\frac D{2N}\mathbb E_\mu G^2.
```

The combined estimate, with any fixed exponent in $`(0,1)`$ and all frequencies, shows $`J`$ is bounded below, since $`r\le1`$ in that estimate. But the sum over the bands of $`D m_0/(2N)`$ is at most one. Consequently in some band we have

```math
\mathbb E_\mu G^2\gg m_0. \tag{1}
```

Use this band henceforth.

## 2. Conditioning on an incidence

Index the band by $`i`$. Give $`x`$ the probability law $`\nu=S\,d\mu/m_0`$. Conditional on $`x`$, draw a label $`i`$ with probabilities

```math
\pi_x(i)=\frac{1_{c_i\mid x}}{b_i S(x)}.
```

We also write $`\nu`$ for this joint law. Equivalently, first choose $`i`$ with probabilities $`1/(c_i b_i m_0)`$ and then take $`x=c_i n`$ with $`n`$ an independent Haar integer. The quotient $`n`$ will be called the spare part.

By (1) there are constants $`0<g<1<C`$ such that

```math
E=\{x:G(x)\ge g,\ S(x)\le C\},\qquad \nu(E)\gg1.
```

Indeed $`\mathbb E_\nu(G^2/S)\gg1`$ and $`G^2/S`$ is bounded above by both $`G`$ and $`1/S`$ on the support. On $`E`$ use a second probability measure $`\omega_x`$ on labels. Draw $`k`$ conditional on success in the definition of $`G(x)`$, choosing one successful label in a fixed order. This measure satisfies

```math
\omega_x(i)\le\frac{1_{c_i\mid x}}{g b_i}
  \le(C/g)\pi_x(i). \tag{2}
```

In particular any exceptional probability $`o(1)`$ under the incidence law remains $`o(1)`$ on conditioning on $`E`$ and using $`\omega_x`$.

## 3. Choice of prime range

Let $`B\ge 2`$ be the lower bound on all defects in the theorem. Write

```math
H=\log\log N,\qquad d=\max(2,\log(\log N/\log B)),
  \qquad d=o(H).
```

Consider a real parameter $`l`$ tending to infinity in the range

```math
100 d\le l\le H/2.
```

All estimates below hold uniformly there unless a further restriction is specified. Set

```math
\mathcal P=\{p\text{ prime}: N^{e^{-l}}\le p\le N^3\}.
```

In particular the least possible prime here is at least $`\exp(\sqrt{\log N})`$. Given an incidence $`(x,i)`$, write $`K(n)`$ for the number of these primes dividing $`n=x/c_i`$. Under the joint law it is a sum of independent Bernoulli variables of means $`1/p`$, of mean $`l+O(1)`$ by Mertens' theorem and variance $`O(l)`$.

Conditional on $`x`$ put

```math
r_p(x)=\Pr_{\pi_x}(p\mid n)
  =\frac{1_{p\mid x}S(x/p)}{S(x)},\qquad
s_p(x)=-\log r_p(x).
```

We read the numerator as zero unless $`p\mid x`$. Whenever $`p\mid n`$ the value $`s_p(x)`$ is finite. The sum over $`p\in\mathcal P`$ of $`r_p(x)`$ is the conditional mean of $`K(n)`$.

We will use the elementary estimate

```math
\mathbb E_\nu 1_E\sum_{p\in\mathcal P} r_p(1-r_p)
  \ll\sqrt l. \tag{3}
```

Changing variables at $`p`$ gives the left side as

```math
\sum_{p\in\mathcal P}\frac1p\mathbb E_\nu\left[
  1_E(px)\left(1-\frac{S(x)}{S(px)}\right)\right]
  \le \frac1g\sum_{p\in\mathcal P}\frac1p\mathbb E_\nu
[f(S(px))-f(S(x))]
```

where $`f(s)=\min(s,C)`$. We used $`S(px)\ge S(x)`$ and $`g\le S(px)\le C`$ on the indicated event. With $`x=c_i n`$, the last sum without $`1/g`$ is exactly the covariance of $`K(n)`$ with $`f(S(x))`$, giving (3).

## 4. A further restriction on the parameter

Choose a parameter $`l`$ in the above range with $`l\to\infty`$ and a further $`a\to\infty`$ with

```math
a=o(l),\qquad
\nu\{a\le|\log S(x)|\le 8l\}=o(1). \tag{4}
```

Indeed start at $`l_1=\max(\sqrt H,100d)`$ and let $`K_0\to\infty`$ slowly with $`\log K_0=o(\log(H/l_1))`$. Use $`l_{j+1}=10 K_0 l_j`$ up to $`H/2`$ with $`a_j=l_j/K_0`$. The number of disjoint ranges in (4) tends to infinity. Choose one with smallest mass.
