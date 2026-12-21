# Discrete and continuous phases on the same list of returns

Let $`V`$ be at most $`N`$ distinct positive integers and $`N\to\infty`$. Write

```math
E(V)=\#\{(u,v,w,z)\in V^4:u+v=w+z\},\qquad
p_N(V)=\Pr_{t\in\mathbb T}(\min_{v\in V}\|vt\|>1/N).
```

[Main theorem](README.md) · [Moment estimates](moments.md)

Fix an integer $`q\ge2`$ with $`N>2q`$. Sample $`T`$ uniformly in $`[0,1)`$. At each rational center $`m/v`$ in the real line keep its smallest speed $`v\in V`$. Form the list $`D_q(T)`$ of those representatives $`(m,v)`$ with

```math
|vT-m|\le q/N.
```

Each speed occurs at most once. For phases $`(\alpha,\beta)\in\mathbb T^2`$, let

```math
L_q(\alpha,\beta)=
  \sum_{(m,v)\in D_q(T)}
\mathbf 1_{\|\alpha m+\beta v\|\le1/(2q)}.
```

Use two phase laws, independent of $`T`$.

* The discrete experiment uses $`\alpha=a/q`$ with $`a`$ uniform in $`(\mathbb Z/q)^\times`$ and $`\beta=b/q`$ with $`b`$ independent uniform modulo $`q`$.
* The continuous experiment uses independent Haar phases $`\alpha,\beta`$.

Write $`P_q^d,P_q^c`$ for their probabilities of $`L_q=0`$, including the randomness of $`T`$.

**Proposition.** The following estimates hold.

1. For any $`V`$, $`0\le P_q^d-p_N(V)\le\Delta_q`$ with $`\Delta_q\ge0`$ satisfying, for every finite set $`\mathcal Q`$ of pairwise coprime moduli below $`N/2`$,

```math
\sum_{q\in\mathcal Q}\frac{\Delta_q}{q}
  \le 2\sqrt{\sum_{q\in\mathcal Q}1/q}.
\tag{1}
```

2. If $`E(V)=o(N^3)`$, then for each fixed $`q\ge4096`$,

```math
\liminf_{N\to\infty} P_q^c\ \ge\ 1/2000.
\tag{2}
```

Thus on a near-cover with $`E(V)=o(N^3)`$ the two phase laws have a fixed positive gap in avoidance probability on almost all primes in reciprocal weight. Precisely, writing $`H_J=\sum_{4096\le q\le J,\ q\text{ prime}}1/q`$, the lower limit in $`N`$ of the weighted mean of $`P_q^c-P_q^d`$ is at least $`1/2000-2/\sqrt{H_J}`$ for $`H_J>0`$. This limit order keeps the experiments finite. Both use exactly the same observed list. The discrete phase law may detect congruences invisible to the continuous law, and the proposition alone does not exclude near-covers with $`E(V)=o(N^3)`$.

## 1. Counting the representatives

Let $`r_v(m)`$ indicate that $`v`$ is the least speed at $`m/v`$. It is periodic modulo $`v`$. Set

```math
M=\frac2N\sum_{v\in V}\mathbb E_{m\bmod v}r_v(m)\le2.
```

This is the sum of the retained interval lengths at radius $`1/N`$. Put $`d=|D_q(T)|`$, $`\lambda=d/q`$, and $`y_{m,v}=N(vT-m)/q`$. Integrating each interval gives

```math
\mathbb E\lambda=M,\qquad
\mathbb E\sum_{D_q(T)}|y_{m,v}|=qM/2,\qquad
\mathbb E(d)_2\le4q^2. \tag{3}
```

Here $`(x)_j=x(x-1)\cdots(x-j+1)`$. For the last assertion, two distinct labels $`v,w`$ contribute at different centers with probability at most $`4q^2/N^2`$. Indeed the differences of centers form a uniform lattice of mesh $`1/\operatorname{lcm}(v,w)`$ and multiplicity $`\gcd(v,w)`$. The overlap of two real intervals of radii $`q/(Nv),q/(Nw)`$ is even and decreasing on the positive half-axis. Sum on both sides of the lattice with zero omitted and bound by the integral times the reciprocal mesh and multiplicity. Translating by integers accounts for wraparound.

## 2. Discrete phases

A hit in the discrete experiment means $`q\mid m+hv`$ with $`h=ba^{-1}`$ uniform modulo $`q`$. Replacing $`T`$ by $`T+h`$ gives a uniform lift on $`[0,q)`$, relabels the numerator by $`m+hv`$, and leaves the representative convention unchanged. Allowing every label at a center in this lift, the selected intervals are exactly the originals pulled back from the uniform point $`(T+h)/q`$. Keeping only representatives can reduce that union, so $`P_q^d\ge p_N(V)`$.

The expected number of retained selected intervals in this lifted experiment equals

```math
M_q=\frac2N\sum_{v\in V}
\mathbb E_m\big[q\mathbf 1_{q\mid m}r_v(m)\big],
```

where $`m`$ is uniform modulo a common multiple of $`q`$ and $`v`$. Each such interval comes from a retained original interval. Indeed a smaller speed at the divided center would still be present after multiplying the center by $`q`$. Mapping original centers modulo one to lifted centers modulo $`q`$ by multiplication by $`q`$ is injective. Thus $`M_q\le M`$ and the lost probability is at most $`\Delta_q=M-M_q`$.

For all $`q`$ in (1) together sample $`m`$ uniformly modulo a common multiple of $`v`$ and all moduli. The random variables $`\mathbf1_{q\mid m}`$ are independent with means $`1/q`$. Consequently

```math
\sum_{q\in\mathcal Q}\frac{\Delta_q}{q}
  =\frac2N\sum_v\mathbb E_m
r_v(m)\sum_{q\in\mathcal Q}(1/q-\mathbf1_{q\mid m})
  \le 2\sqrt{\sum_{q\in\mathcal Q}1/q}
```

by Cauchy–Schwarz. This also proves (1) when many speeds have high valuations at the tested primes.

## 3. Continuous phases and low moments

For any two representatives at distinct centers the matrix with rows $`(m,v)`$ has nonzero determinant. Thus the corresponding phases are independent Haar variables on the circle. For triples, let $`q`$ be fixed. If $`E(V)=o(N^3)`$ then with probability tending to one the list has no triple of distinct representatives satisfying

```math
c_1v_1+c_2v_2+c_3v_3=0
```

for any fixed finite collection of nonzero coefficient triples with all entries nonzero. Indeed for each triple of coefficients the number of speed triples is at most $`\sqrt{N E(V)}`$ by Cauchy–Schwarz twice, first over the target speed, then on the two scaled difference counts. The different-center pair bound in (3) proves the assertion. A relation between three rows $`(m_i,v_i)`$ with a zero coefficient is impossible by the determinant condition.

It follows that on $`\{d\le3q\}`$ the conditional third falling factorial moment of $`L_q`$ under the continuous phase law equals $`(d)_3/q^3`$ up to an error tending to zero in $`L^1(T)`$ for fixed $`q`$. To see this approximate the indicator of the product of three arcs from above and below in integral by trigonometric polynomials. The integral of every nonconstant mode vanishes except on lists with a corresponding bounded row relation. There are at most $`(3q)^3`$ ordered triples on the stated event. Send the approximation error to zero after taking $`N\to\infty`$.

Write $`L=L_q(\alpha,\beta)`$ for the continuous count, $`P=\Pr(L=0)`$, and $`B=\Pr(L\notin\{1,4\})`$. The cubic

```math
Q(L)=(1-L)(L-4)^2=16-16L+6(L)_2-(L)_3
```

has conditional mean on $`\lambda\le3`$ equal to

```math
(2-\lambda)((2-\lambda)^2+4)
  +\frac{\lambda(3\lambda-6)}q-\frac{2\lambda}{q^2}
  +o_{L^1,q}(1).
```

The two correction terms together are at least $`-6/q`$ on this range. On $`\lambda\le2`$ use $`Q(L)\le16\mathbf1_{L=0}`$ to obtain

```math
D=\mathbb E(2-\lambda)_+\le4P+\frac{3}{2q}+o_q(1).
```

Since $`M\le2`$, both $`\mathbb E(\lambda-2)_+`$ and $`\Pr(\lambda>3)`$ are at most $`D`$. On $`\lambda\le3`$ the leading cubic is at least $`-5(\lambda-2)_+`$. The integer inequality $`Q(L)\le18\mathbf1_{L=0}-2\mathbf1_{L\notin\{1,4\}}`$ now gives

```math
B\le9P+\tfrac72 D+3/q+o_q(1)\le23P+9/q+o_q(1). \tag{4}
```

## 4. A single crossing

Move the phases along the direction $`(-1,T)`$ by $`hN/q^2`$, where $`h=1/32`$. The new pair is Haar conditionally on $`T`$, and each arc test moves by $`h y_{m,v}/q`$. Thus it toggles with probability $`2h|y_{m,v}|/q`$. The toggle events for distinct representatives are pairwise independent, conditionally on $`T`$. If $`C`$ is their total number, (3) gives

```math
\Pr(C=1)\ge\mathbb E C-\mathbb E(C)_2\ge hM-16h^2.
```

When exactly one toggles the two counts differ by one, so at least one is outside $`\{1,4\}`$. This yields

```math
B\ge M/64-1/128\ge 3/128-D/64.
```

Combining with (4) proves $`24P\ge3/128-10/q-o_q(1)`$, which implies (2).

The proof uses the energy assumption only for bounded row relations inside a fixed observed list. The continuous avoidance estimate also holds on any sequence on which the probability of each such relation tends to zero.
