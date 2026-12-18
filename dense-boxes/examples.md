# Sparse subsets and the axis alternative

[Main results and proof index](README.md)

## 1. A set of indices with few additive coincidences

For an odd prime $`p`$ and an integer $`M\ge1`$, put

```math
R=4p^2,\qquad
T=\{2p x+(x^2\bmod p):0\le x<p\},\qquad
S=R\{0,\ldots,M-1\}+T,
```

using least nonnegative residues. The set $`T`$ lies in $`[0,R/2)`$ and a sum of two members determines the unordered pair. Indeed the sum determines the sum of the two indices and the sum of their squares modulo $`p`$, since the two small residues add to less than $`2p`$. As $`p`$ is odd these determine the product and hence the unordered pair modulo $`p`$. Both indices lie in $`\{0,\ldots,p-1\}`$.

Thus $`|S|=Mp`$ and $`E(S)\le 2M^3p^2`$. The two $`T`$ terms in a sum cannot carry into the $`R`$ place, so the energy factors, with $`E(T)=2p^2-p`$ and interval energy at most $`M^3`$.

## 2. A translated progression

Take $`M=D^8`$ and

```math
V=\{1+D j:j\in S\},\qquad N=Mp.
```

Here $`D\ge2`$ and the [planar theorem](README.md#1-theorem) has $`n=(1,D)`$, $`I=1`$, $`J=RM`$ and

```math
K=4p,\qquad H=4pD,\qquad E(V)/N^3\le 2/p.
```

There are no unshifted labels. For example take $`D=2^p`$ and let $`p\to\infty`$. We have $`K=N^{o(1)}\to\infty`$, $`H=N^{1/8+o(1)}`$ and $`J\ge H^4`$ eventually. The uncovered probability is bounded below by a positive constant by the theorem. One can also take $`D=p^j`$ with any sufficiently large fixed integer $`j`$. Indeed $`K\le H^c`$ eventually for $`c(j+1)>1`$, and $`J\ge H^4`$ for large $`p`$. Then $`K=4N^{1/(8j+1)}`$ grows as a fixed positive power. Both statements use only the energy bound and the theorem.

## 3. A nonproper containing box

With the same parameters put

```math
V=\{a+Mb+8M^2D j:1\le a\le M,\quad 0\le b<M,\quad j\in S\},
  \qquad N=M^3p.
```

The first two places give exactly the interval $`[1,M^2]`$ on integers and two such elements cannot carry into the third place. Thus the labels are distinct and $`E(V)/N^3\le2/p`$. The containing box with half-lengths $`M,M,RM`$ is nonproper because $`(M,-1,0)`$ lies in the kernel. Here $`K=4p`$ and $`H=32pD`$. Both choices of $`D`$ in §2 give $`M\ge H^4`$ eventually. The theorem again bounds the uncovered probability below by a positive constant.

## 4. Why the axis occurs

Put $`N=m^8`$ with $`m\to\infty`$, $`n=(m^9,1)`$ and $`L=(1,N)`$. Then $`K=1`$, $`H=m`$ and $`V=\{1,\ldots,N\}`$ consists of unshifted labels. Every time is covered since two among $`0,t,\ldots,Nt`$ have distance at most $`1/(N+1)`$ modulo one. All reduced pair heights are at most $`N`$, so the bounded-equation alternative with its lower bound on pair heights cannot hold.
