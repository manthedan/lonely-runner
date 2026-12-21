# Multipliers on residues with another approximation

Write $`\lesssim`$ for an upper bound up to $`H^{o(1)}`$, using the conventions of [High incidence §1](../width-source/incidences.md#1-a-pair-count). Throughout $`r`$ is a positive integer and $`\mathcal D`$ a set of at most $`D`$ positive integers $`\rho\asymp_*r`$. For a unit residue $`a\bmod r`$ say $`\rho`$ witnesses $`a`$ when there is an integer $`h`$ with

```math
a\rho\equiv h\bmod r,\qquad 0<|h|\le J,
```

where $`1\le J`$ and $`J/r`$ saves a fixed power. In the application the witness comes from another reduced fraction, so the exclusion of $`h=0`$ is essential.

For an interval $`I`$ of real length at most $`L`$, $`L\gtrsim1`$, define the positive matrix on the unit residues $`\mathcal U_r`$ by

```math
T_I f(c)=\sum_{\substack{m\in I\cap\mathbb Z\\
(m,r)=1}} f(mc).
```

Write $`P`$ for the orthogonal projection to constant functions on those residues. We use counting measure.

## 1. A single witness

Suppose $`I\subseteq[1,L]`$ and $`f`$ vanishes off the residues with a specified witness $`\rho`$. Then

```math
\|T_I f\|_2^2
  \lesssim L(1+L J/r)\|f\|_2^2. \tag{1}
```

Indeed the Gram kernel between input residues $`a,a'`$ counts pairs of unit multipliers $`m,n`$ with $`m a=n a'\bmod r`$ (interchanging the two multiplier names if needed). Put $`a\rho=h,\ a'\rho=h'\bmod r`$ using the indicated representatives.

At fixed $`a,m`$ we need

```math
m h+k r=n h',\qquad |k|\le 2 L J/r.
```

The left side is nonzero because $`m`$ is a unit modulo $`r`$ and $`0<|h|<r`$. Hence each $`k`$ allows subpower many $`n`$ by the divisor bound, and each $`n`$ determines $`a'`$. The maximum row sum gives (1).

## 2. Joint counting

Take an input set $`E`$ of residues, each having at least $`Z\ge1`$ witnesses from $`\mathcal D`$. For a fixed unit residue $`a`$, consider the pairs

```math
0<|m|, |n|\le T,\qquad
m a\equiv n a'\bmod r,\qquad a'\in E,
```

where $`T\gtrsim1`$ and both coordinates are nonzero. We allow nonunits. For $`T<r`$ the number of triples $`m,n,a'`$ is at most

```math
\lesssim Z^{-1}
  \left(T\sqrt{D J}+T^2 D J/r\right). \tag{2}
```

The same bound applies for all $`T`$ if we count only unit pairs.

For proof count also a witness $`\rho`$ of $`a'`$ and divide by $`Z`$. Put $`d=(m,r)=(n,r)`$ and $`e=(d,\rho)`$. Fix $`d,e`$ at subpower cost, with $`d<r`$ since $`r`$ grows, and use

```math
i=m/d,\qquad j=(n/d) h',\qquad
a'\rho\equiv h'\bmod r,\quad 0<|h'|\le J.
```

Thus for this witness we need lattice points

```math
\begin{gathered}
i a\rho\equiv j\bmod r/d,\qquad e\mid j ,\\
|i|\le T/d,\qquad |j|\le T J/d,\qquad i j\ne0.
\end{gathered} \tag{3}
```

At each such point choose $`n,h'`$ by the nonzero product, at subpower cost. Since $`n/d`$ is a unit modulo $`r/d`$, this determines $`a'`$ modulo $`r/d`$. Lifting it back with $`\rho a'\equiv h'`$ gives at most $`(d,\rho)=e`$ choices.

The lattice in (3) has covolume at least $`r/d`$. If the points satisfying (3) have rank two, their number is $`\lesssim T^2 J/(d r)`$ by triangulating their hull. Multiplying by $`e\le d`$ and summing over witnesses gives the second term of (2) before dividing by $`Z`$.

In rank one let $`(i_0,j_0)`$ generate the lattice on the line, using also $`e\mid j_0`$. Group witnesses according to a dyadic scale

```math
B\asymp \max(|i_0|,|j_0|/J).
```

This generator has both coordinates nonzero, so $`B\gtrsim1`$ and there are at most $`O(T/(d B))`$ points of (3). The number of witnesses in this group is

```math
\lesssim \min(D,d B^2 J/e).
```

Indeed for a fixed $`i_0`$ and one of $`O(BJ/e)`$ possible $`j_0`$, the congruence permits at most $`(i_0,r/d)`$ classes of $`\rho`$ modulo $`r/d`$. Each class gives $`\lesssim d`$ values and the sum of these gcds for $`1\le|i_0|\lesssim B`$ is $`\lesssim B`$ by the divisor bound. Thus this group costs

```math
\lesssim \frac{e T}{d B}\min(D,d B^2 J/e)
  \lesssim T\sqrt{(e/d) D J}
  \lesssim T\sqrt{D J}.
```

Summing dyadic scales proves (2).

## 3. Subtracting constants

For $`f`$ supported on $`E`$, (2) with unit multipliers gives

```math
\|T_{[1,L]} f\|_2^2
  \lesssim \frac{L\sqrt{D J}+L^2 D J/r}{Z}\|f\|_2^2. \tag{4}
```

If $`L\gtrsim\sqrt r`$, we also have, for **any** interval of length at most $`L`$,

```math
\|(1-P)T_I f\|_2^2
  \lesssim \frac{L}{Z}\left(\sqrt{D J}+D J/\sqrt r\right)
\|f\|_2^2. \tag{5}
```

To prove (5), let $`\lambda(a,a')`$ be the shortest Euclidean length of a nonzero integer pair $`(m,n)`$ with $`m a\equiv n a'\bmod r`$, without a unit requirement. This lattice has covolume $`r`$ and $`\lambda(a,a')\ll\sqrt r`$ by comparing the residues on a square of side $`\lceil\sqrt r\rceil`$. We claim that the Gram kernel of $`(1-P)T_I`$ is bounded in absolute value by

```math
\lesssim L/\lambda(a,a'). \tag{6}
```

On this lattice the two coordinates have equal gcd with $`r`$. Expand the requirement that they be units by Möbius inversion on that gcd. Requiring both divisible by $`d\mid r`$ gives a lattice of covolume $`r d`$ and shortest length at least $`\lambda(a,a')`$. For $`I`$ of actual length $`L_0`$ the number of these points in $`I^2`$ differs from $`L_0^2/(r d)`$ by

```math
O(1+L/\lambda(a,a')).
```

For detail, let $`s`$ be the actual shortest length in the smaller lattice and use lines parallel to a shortest vector. The separation of the lattice lines is $`r d/s\gg s`$, since the vector is primitive in that lattice and $`s\ll\sqrt{r d}`$ by the same square argument after division by $`d`$. On each of $`O(1+L/s)`$ lines, the count differs by $`O(1)`$ from chord length divided by $`s`$. The chord length function on the perpendicular axis has total variation $`O(L)`$, so replacing its sum by its integral divided by line spacing costs $`O(L/s)`$ after dividing by $`s`$. This gives the discrepancy estimate.

The Möbius sum of the main terms is $`L_0^2\varphi(r)/r^2`$. The constant contribution in the Gram kernel is

```math
\frac{1}{\varphi(r)}
  \left(\#\{m\in I\cap\mathbb Z:(m,r)=1\}\right)^2
  =\frac{L_0^2\varphi(r)}{r^2}+O\big(H^{o(1)}(1+L/r)\big)
```

by the divisor bound. As $`L\gtrsim\sqrt r`$, this proves (6).

For each $`a`$ sum over $`a'\in E`$ in dyadic ranges $`\lambda(a,a')\asymp T`$. Each such $`a'`$ gives a pair counted in (2) with at most a constant change to $`T`$. Indeed a shortest pair has neither coordinate zero since its length is $`O(\sqrt r)`$ and $`a,a'`$ are units. Multiplying (2) by $`\lesssim L/T`$ and summing over $`T\ll\sqrt r`$ bounds the absolute row sum by the coefficient of $`\|f\|_2^2`$ in (5). This completes the proof.
