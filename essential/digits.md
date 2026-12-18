# Reading an arithmetic digit at a private hit

[Main results and proof index](README.md)

We work at the ordinary radius $`1/N`$, with $`|V|\le N`$, no bound on the speeds and no random phases. Evaluate hits modulo one, omitting endpoints. In the test below take any real lift of $`u`$ and keep $`T`$ real, or equivalently modulo $`q`$. Reducing $`T`$ modulo one before reading the digit would generally change it. Write

```math
K(t)=\#\{v\in V:\|vt\|<1/N\},\quad
\epsilon=|\{K=0\}|,\quad P_v=\{K=1,\ \|vt\|<1/N\},\quad
P=\bigcup_v P_v,\quad \eta=|P|.
```

Thus $`P_v`$ consists of private hits, with the count taken before any merging.

## 1. The finite test

Suppose $`\eta>0`$. Draw $`u`$ uniformly on $`P`$ and let $`v`$ be its unique speed. Take any integer $`2\le q\le N/2`$. Write $`q_p=p^{\nu_p(q)}`$ and $`d_p=p^{\nu_p(v)}`$ for each prime $`p\mid q`$. Use indices $`j=(j_p)_{p\mid q}`$ with $`0\le j_p<q_p`$. Put

```math
h_v(j)=\sum_{p\mid q}\frac{j_p}{q_p d_p},\qquad
A_v(j)=qv h_v(j)=\sum_{p\mid q}(q/q_p)(v/d_p)j_p.
```

Since the coefficient at $`j_p`$ is a unit modulo $`q_p`$ and the other terms vanish there, $`A_v`$ bijects the indices to residues modulo $`q`$.

Draw $`J`$ uniformly among the $`q`$ indices, independently. Present the tester with $`v,q`$ and the $`q`$ bits

```math
B_\ell=\mathbf1\{\text{some }w\in V\setminus\{v\}
\text{ hits at }T/q+h_v(\ell)\},\qquad
T=q(u-h_v(J)). \tag{1}
```

The tester sees the bits without $`T`$. Put $`k`$ equal to the nearest integer to $`vT`$. Since $`q\le N/2`$,

```math
k=q\,\operatorname{nearest}(vu)-A_v(J),\qquad
k\bmod q=-A_v(J)\bmod q. \tag{2}
```

In particular this residue is uniform even given $`u,v`$.

The rule accepts a proposed residue $`z`$ precisely when $`B_\ell=0`$ at the index satisfying $`-A_v(\ell)=z\bmod q`$. Its true acceptance probability is one. For an independent uniform residue the probability is at most

```math
\frac1q+\frac1{q\eta}\min\{N\epsilon,\sqrt{6\epsilon}\,(\sigma(q)-1)\},
  \qquad \sigma(q)=\sum_{r\mid q}r. \tag{3}
```

In particular, if $`q`$ is a prime power the factor $`(\sigma(q)-1)/q`$ is at most two. The control tends to zero for any growing prime powers through $`N/2`$ provided $`\epsilon\to0`$ and $`\liminf\eta>0`$. There is no dependence on valuations of the speeds or on a rate of convergence of $`\epsilon`$. Under coverage up to a null set the tester identifies the residue uniquely almost surely. For $`q=p^a`$, formula (1) is simply $`T=qu-J/d_p`$ and the slots are $`(T+\ell/d_p)/q`$.

## 2. Counting preimages

For $`1\le r\le N/2`$ let $`X_r(s)`$ count all **distinct** rational centers $`c=m/w\bmod1`$ for which $`w\in V`$ and $`\|s-c\|<r/(Nw)`$. Even without any sparsity or coverage hypothesis,

```math
\int X_r^2\le 2r+4r^2\le6r^2. \tag{4}
```

The first moment is at most $`2r`$. For the off-diagonal sum, upper bound by all pairs of different centers, without merging. For speeds $`v,w`$, differences on the circle range over the grid of step $`h=1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. Write $`F(x)`$ for the overlap of centered intervals of lengths $`2r/(Nv),2r/(Nw)`$ with center displacement $`x`$ on the real line. It is even and nonincreasing on the positive half-axis. The periodic overlap is its periodization. Omitting the equal centers and comparing the sum over nonzero grid points with the integral bounds the contribution by

```math
\gcd(v,w)\,h^{-1}\int F
  =vw\frac{2r}{Nv}\frac{2r}{Nw}=\frac{4r^2}{N^2}.
```

This proves (4).

At the true position $`\ell=J`$ there is no other hit. At $`\ell\ne J`$ the speed $`v`$ cannot hit because the change of its phase has distance at least $`1/q\ge2/N`$ from zero. Thus every extra accepted residue corresponds to an uncovered time

```math
s=u+h_v(\ell)-h_v(J).
```

Fix $`J`$ and for each $`\ell\ne J`$ write $`(\ell_p-J_p)/q_p=n_p/r_p`$ in lowest terms, using $`0/1`$ for zero. Put $`r=\prod_{p\mid q}r_p>1`$. For given $`r,s`$ we count preimages $`(u,v,\ell)`$ with $`u\in P_v`$. Write $`m=\operatorname{nearest}(vu)`$, choosing a representative of $`u`$ so the displayed formula for $`s`$ holds exactly in $`\mathbb R`$. Then

```math
c=\frac{rm}{v}+\sum_{p\mid r}\frac{r n_p}{r_p d_p}
```

is a rational center of $`v`$ counted by $`X_r(rs)`$, since $`|rs-c|<r/(Nv)`$. Its representative is uniquely determined by $`rs`$ and the center modulo one, since $`|rs-c|<1/2`$.

For every $`p\mid r`$,

```math
d_p c\equiv (r/r_p)n_p\bmod r_p \tag{5}
```

as rationals with denominator prime to $`p`$. Indeed the $`m`$ term and the other terms vanish modulo $`r_p`$ after multiplication by $`d_p`$. The displayed right side is a unit at $`p`$, so the exact $`p`$-part of the reduced denominator of $`c`$ is $`d_p`$. Hence $`c`$ determines $`d_p`$, and then (5) determines $`n_p`$ modulo $`r_p`$. Because $`J`$ is fixed, this specifies $`\ell_p`$ in its prescribed range. For $`p\nmid r`$ simply use $`\ell_p=J_p`$. Thus $`c`$ gives the entire shift and hence $`u`$. Privacy at $`u`$ gives $`v`$ uniquely. This bounds the number of preimages by $`X_r(rs)`$.

All shifts used in the change of variables are translations on each $`P_v`$. For fixed $`J`$ the expected number of extra acceptances is therefore at most

```math
\frac1\eta\sum_{\substack{r\mid q\\r>1}}
\int_{\{K(s)=0\}} X_r(rs)\,ds
  \le\frac{\sqrt{6\epsilon}}\eta\sum_{\substack{r\mid q\\r>1}}r.
```

The inequality uses (4) and preservation of normalized length by multiplication by $`r`$. Alternatively, at each fixed $`s,J`$ each speed $`v`$ can be the private witness of at most one preimage. Indeed the $`q`$ choices of $`\ell`$ give $`q`$ evenly spaced phase values of $`v u`$ modulo one, so at most one hits. Thus the total integral is also bounded by $`N\epsilon/\eta`$. Adding the true index and dividing by $`q`$ proves (3).
