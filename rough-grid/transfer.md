# Sampling a grid in one arithmetic progression

[Main results and proof index](README.md)

This argument applies at any fixed height. All selections of the speeds are allowed. Write $`A=A_N\subseteq[1,CN]\cap\mathbb Z`$ and let $`p_N(A)`$ be the probability of $`\|v\theta\|>1/N`$ for every $`v\in A`$ at uniform time $`\theta`$ modulo one. Take a fixed $`C\ge1`$ and an integer $`u=u_N=o(N)`$, possibly zero.

## 1. The test

For $`s=j/N\in(0,1)`$ call $`j`$ good if for **every** $`t\in[0,1]`$ there are integers $`m,n`$ with

```math
1\le m\le C/s,\qquad |mt+n|\le s,\qquad
mj+nu\in A. \tag{1}
```

In particular at $`u=0`$ the finite set of multipliers $`m`$ with $`mj\in A`$ must cover the entire circle at radius $`s`$.

**Sampling theorem.** Let $`P\to\infty`$, $`Q=\prod_{p\le P}p`$ over primes, and assume $`N/Q^2\to\infty`$ and $`Q^2 p_N(A)\to0`$. For each fixed compact interval $`I\subset(0,1)`$,

```math
\max_{r\bmod Q:\ \gcd(r,u,Q)=1}\
  \frac QN\#\{j\equiv r\bmod Q:j/N\in I,\ j\text{ is not good}\}
  \longrightarrow0. \tag{2}
```

For an ordinary almost cover, $`p_N(A)\to0`$, one can always choose $`P`$ tending to infinity sufficiently slowly. Thus all but $`o(N)`$ of the $`j<N`$ with $`\gcd(j,u)=1`$ are good, by summing over the classes and exhausting $`(0,1)`$. For $`u=1`$ this includes every class. For $`u=0`$ assertion (2) itself is useful as a **relative** bound in each unit class, however small its absolute mass.

## 2. Many progressions in a dense set

For fixed $`L\ge1`$ and $`\delta>0`$, a set $`E\subseteq\{1,\ldots,M\}`$ of size at least $`\delta M`$ contains at least $`c_{\delta,L}M^2`$ progressions $`x+\ell d`$ for $`-L\le\ell\le L`$ with $`d>0`$, for all sufficiently large $`M`$. One may also require $`d\le\epsilon M`$ for fixed $`\epsilon>0`$, adjusting the constant.

Here is the averaging argument. Fix $`B`$ so large that every subset of $`[1,B]`$ of density at least $`\delta/4`$ contains a nonconstant arithmetic progression of length $`2L+1`$. We use [Szemerédi's theorem, as stated in Green and Tao, Proposition 2.1](https://arxiv.org/pdf/math/0404188#page=3). To use the cyclic formulation embed $`[1,B]`$ in the group of order $`4B`$, lower the density to $`\delta/16`$, and ask for length at least four. Within the embedded interval the consecutive differences agree as integers. Reverse the progression if necessary.

For each $`1\le b\le cM`$ with $`c>0`$ small enough that $`Bb\le\min(\delta M/4,\epsilon M)`$, use all translates of $`0,b,\ldots,(B-1)b`$ inside $`[1,M]`$. Each position across the translates sees at least $`\delta M-Bb`$ elements of $`E`$. Thus $`\gg_\delta M`$ translates have density at least $`\delta/4`$. Each supplies a progression as required. A given output occurs in at most $`B^2`$ inputs, by specifying the starting index and index difference of the output in the longer progression. This proves the estimate.

## 3. Preserving the finite pattern

Suppose (2) fails. In some admissible class $`r`$, on a subsequence, there are at least $`\delta N/Q`$ bad $`j`$ for fixed $`\delta>0`$. We make the following choices with constants independent of $`P,N,r,u`$.

On $`I`$ only bounded $`m`$ and $`n`$ occur in (1). Split into finitely many patterns, recording $`M_0=\lfloor C/s\rfloor`$ and exactly which $`mj+nu`$ belong to $`A`$ for $`1\le m\le M_0`$ and $`|n|\le M_0+1`$. For one such pattern set

```math
\tau=\max_{0\le t\le1}\ \min_{\text{recorded present }(m,n)}
|mt+n|,
```

taking $`\tau=+\infty`$ for an empty pattern. Badness is $`s<\tau`$. Delete small fixed neighborhoods of the finitely many finite thresholds $`\tau`$ and the finitely many endpoints $`C/m`$ in or near $`I`$ for the relevant $`m`$, including $`M_0+1`$. In one residue class an interval of length $`\eta`$ in $`s`$ costs at most $`\eta N/Q+1`$. Thus we may retain $`\gg N/Q`$ bad indices with the same pattern, a common maximizing $`t_0`$ and a fixed margin $`\kappa>0`$ such that

```math
\tau\ge s+\kappa,\qquad
M_0+\kappa<C/s<M_0+1-\kappa,\qquad s+\kappa<1. \tag{3}
```

In the empty case use any $`t_0`$. In particular for every retained $`j`$,

```math
mj+nu\notin A \quad
(1\le m\le M_0,\quad |mt_0+n|<s+\kappa).
```

Let $`D=\operatorname{lcm}(1,\ldots,M_0)`$ and $`L=(M_0+1)D`$. Apply §2 to the retained indices in the progression $`r+Q\mathbb Z`$ cut to $`[1,N]`$. We get $`\gg (N/Q)^2`$ pairs $`j,d`$ with $`d>0`$, all $`j+\ell Qd`$ retained for $`|\ell|\le L`$, and $`DQd/N`$ as small as prescribed by a fixed positive constant. Put

```math
v=u+DQd.
```

For any $`m,n`$ missing in the common pattern,

```math
mj+nv=m\big(j+(nD/m)Qd\big)+nu\notin A. \tag{4}
```

This is the point of using the whole progression.

We can retain $`\gg(N/Q)^2`$ pairs with $`\gcd(j,v)=1`$. No prime up to $`P`$ divides both, by the class condition. For larger primes $`p`$, eventually $`p\nmid QD`$, and each of $`j=r+Qx`$ and $`v=u+DQd`$ imposes one congruence on its own variable for divisibility. Since $`j\le N`$, the total cost is

```math
\ll \sum_{P<p\le N}\left(\frac{N}{Qp}+1\right)^2
  \ll \frac{N^2}{P Q^2}+\frac{N}{Q}\log N+N
  =o\big((N/Q)^2\big).
```

The progression count in §2 does not deteriorate with $`P`$.

## 4. Realizing the tests in time

Use a retained coprime pair. Choose integers $`a,b`$ with $`va-jb=1`$. At real times $`\theta`$ consider the two vectors

```math
(s,z)=(j/N,N(j\theta-a)),\qquad
(y,w)=(v/N,N(v\theta-b)).
```

Their determinant is one. They form a basis of the lattice

```math
\{(l/N,N(l\theta-e)):l,e\in\mathbb Z\}.
```

Take $`|z-t_0/s|<\epsilon`$ and $`|y|<\epsilon`$, where $`\epsilon>0`$ is a sufficiently small fixed constant. This uses the step bound in §3 and $`u=o(N)`$. We have $`w=(1+yz)/s>1`$.

Any hit by a label of $`A`$ would be a lattice point $`(X,Z)`$ with $`0<X\le C`$, $`|Z|\le1`$, and $`NX\in A`$. Write its basis coordinates as $`m,n`$. Then

```math
m=wX-yZ,\qquad n=sZ-zX.
```

Since $`w=1/s+O_I(\epsilon)`$, (3) gives $`0\le m\le M_0`$. The case $`m=0`$ is impossible since $`w>1`$. We have $`|n|=O_{I,C}(1)`$ and

```math
|mt_0+n|\le s+O_{I,C}(\epsilon)<s+\kappa.
```

Here we used $`sZ=m s z+n(1+yz)`$. In particular $`|n|\le M_0+1`$. Now $`NX=mj+nv`$ contradicts (4).

For each pair the interval in $`\theta`$ has length $`2\epsilon/(Nj)\gg N^{-2}`$. We project it modulo one. At any time the number of pairs contributing is bounded independently of $`N`$. Indeed each gives a basis with both vectors in a fixed bounded set and determinant one. Express every other such basis in this one. Its entries are bounded integers, and the horizontal coordinates recover $`j,v`$ and hence $`d`$. A change of the lift of time just changes the integer numerators. We obtain $`p_N(A)\gg Q^{-2}`$, a contradiction.
