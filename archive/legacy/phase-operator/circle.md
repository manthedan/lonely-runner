# Filling the circle and all residue classes

[Statement](README.md) · [Fourier estimate](operator.md) · [Application](hits.md)

## 1. A covering theorem

The same integer used in the collision bound controls individual small frequencies. Combining the two estimates gives a uniform covering result. We use separate bounds on the coefficients of the second and third speeds.

In [the setup](README.md#1-setup) assume $`W>0`$, $`1\le M\le H`$, and

```math
|b|\le H,\qquad 0<|c|\le M.
```

Take phases $`t_{zm}`$ within $`CM/X`$ of $`m j z/x`$ modulo one. Start with the probability $`w/(WM)`$ on records and multipliers $`1\le m\le M`$. Use **any** probability dominated by $`A`$ times this one, where $`A\ge1`$ is fixed. Write $`\lambda`$ for its image under the phase map.

**Theorem 4.** Put $`\delta=D_*/W`$. Suppose $`X\ge H`$, so $`\delta>0`$. For $`\delta`$ sufficiently small in terms of $`A,C`$, every point of the circle is within $`O_{A,C}(H/X)`$ of the sum of $`k`$ phases in the support of $`\lambda`$, provided

```math
k\ge K_{A,C}\left(1+\frac{\log(2+X/H)}{\log(1/\delta)}\right).
\tag{15}
```

The phases in a sum may repeat. In particular any fixed positive fraction of the original mass of record and multiplier pairs suffices.

We first prove two estimates for $`F(r)=\int e(rt)\,d\lambda(t)`$. Put $`P=\lfloor\kappa X/H\rfloor`$ with $`0<\kappa\le1/4`$ sufficiently small in terms of $`A,C`$. We may suppose $`P\ge4`$, as otherwise the conclusion is trivial on increasing the implied constant.

## 2. A spectral gap under selection

For $`1\le r\le P`$ we claim $`|F(r)|\le1-\epsilon_0`$ for some $`\epsilon_0>0`$ depending only on $`A,C`$. Fix $`J=\lceil 16A\rceil`$. Discard temporarily those records with $`f\mid lr`$ for some $`1\le l\le J`$. They have original probability at most $`J\delta`$ if $`J\kappa\le1/4`$, since $`lr\le X`$. On any other record write $`\beta=r j z/x`$. Then

```math
\|l\beta\|\ge 3/(4M)\qquad(1\le l\le J).
\tag{16}
```

Indeed take the rounded integer in [§1 of the proof](operator.md#1-a-weighted-phase-inequality) at index $`lr`$ with $`l_{lr}`$ a nearest integer to $`l\beta`$. If that integer relation value were zero, comparison with index zero would give $`f\mid lr`$. Its magnitude is at most $`|b|lr/X+|c|\|l\beta\|`$, giving (16).

For sufficiently small fixed $`\epsilon>0`$ in terms of $`A`$, any arc of length $`\epsilon`$ contains at most $`M/(4A)`$ of the points $`m\beta,\ 1\le m\le M`$, with multiplicities. Here $`M\ge1/\delta`$ since one value of $`|f|`$ has weight at least $`W/M`$. If no two multipliers in the arc differ by $`1\le l\le J`$, the count is at most $`1+M/J`$. Otherwise put $`\tau=\|l\beta\|\in[3/(4M),\epsilon]`$. Within a residue class modulo $`l`$, lift the points to a progression of step $`\pm\tau`$. The total count is at most

```math
l(2+M\tau/l)(1+\epsilon/\tau)
  \ll J+J\epsilon M,
```

which suffices by choosing $`\epsilon`$ small and then $`\delta`$ small.

Take $`C\kappa\le\epsilon/4`$. The perturbation at frequency $`r`$ is at most $`\epsilon/4`$. Thus the image under $`t\mapsto rt`$ of the selected law gives any arc of length $`\epsilon/2`$ mass at most $`A(J\delta+1/(4A))\le1/2`$. Taking the arc centered in the direction of the mean proves the claimed gap.

## 3. Total mass of the large coefficients

For complex weights on $`1\le r\le P`$ we have

```math
\left|\sum_r \rho_r F(r)\right|
  \le B\left(\|\rho\|_2+\sqrt{\delta}\|\rho\|_1\right)
\tag{17}
```

for some $`B=B(A,C)\ge1`$. Indeed in (6) use $`|b|\le H,\ |c|\le M`$ separately, giving a factor $`1+HP/X+M/M\le3`$. Thus the right side of (5) holds with the prefactor replaced by $`O(M)`$. The expansion proving (7) still works since $`PCM/X\le C`$. Average using Cauchy–Schwarz with the selected probability bounded by $`A w/(WM)`$ to obtain (17).

On the set $`E=\{1\le r\le P:|F(r)|\ge2B\sqrt\delta\}`$ take $`\rho_r=\overline{F(r)}`$, zero elsewhere. Then $`B\sqrt\delta\|\rho\|_1\le\|\rho\|_2^2/2`$, proving $`\sum_E|F(r)|^2\le4B^2`$. Thus for $`k\ge2`$,

```math
\sum_{r=1}^P|F(r)|^k\le
  4B^2(1-\epsilon_0)^{k-2}+P(2B\sqrt\delta)^k.
\tag{18}
```

This can be made smaller than any fixed positive constant by (15), taking $`K_{A,C}`$ large and $`\delta`$ sufficiently small that $`2B\sqrt\delta\le\delta^{1/4}`$.

## 4. Testing every arc

Set $`n=\lfloor P/2\rfloor`$ and use the polynomial of degree at most $`P`$

```math
B_n(t)=\left(1-\tfrac14 n^2\sin^2(\pi t)\right)\mathcal F_n(t)^2/n.
```

It is nonpositive when $`\|t\|\ge1/n`$. Its mean is at least $`2/3-1/4`$, and each Fourier coefficient has modulus at most $`1+1/4`$. Indeed the mean of $`\mathcal F_n^2/n`$ is $`2/3+1/(3n^2)`$ by summing its squared triangular coefficients, and $`n\sin^2(\pi t)\mathcal F_n(t)\le1`$. Use (18) with right side below $`1/10`$. The integral of **every** translate of $`B_n`$ against the $`k`$-fold convolution of $`\lambda`$ is positive, by summing the absolute errors over positive and negative frequencies. This proves Theorem 4.

## 5. A residue consequence

Suppose in (1) that all records have the same $`u`$, with $`W>0,\ X\ge H`$, and take $`\delta=D_*/W`$ sufficiently small. For every multiple $`v`$ of $`G=g/u`$ there are $`k+1`$ labels of positive weight and integers satisfying

```math
v=l x+b' y+m_0 z_0+\sum_{i=1}^k m_i z_i,
  \qquad 0\le m_0<u,\qquad
1\le m_i\le H\ (i\ge1),\qquad |b'|\ll H.
\tag{19}
```

Here $`k`$ satisfies (15) for $`A=1,C=0`$. The $`z_i`$ may repeat and $`z_0`$ may be any label of positive weight.

In fact choose $`m_0`$ so that $`v-m_0 z_0=g V`$ with $`V`$ integral, possible since $`(z_0/G,u)=1`$. On replacing $`x,y,z`$ by $`X,Y,z'=z/G`$ the relation becomes

```math
aX+bY+f z'=0.
```

It remains primitive, the new $`u`$ is one, and $`D_*`$ is unchanged. Now $`|f|\le M=\lfloor H/u\rfloor`$. Apply Theorem 4 to these new data at target $`j V/X`$. It gives multipliers $`1\le m'_i\le M`$ such that

```math
j\left(V-\sum_i m'_i z'_i\right)\equiv b'\pmod X
  \quad\text{with}\quad |b'|\ll H.
```

Multiply by $`Y`$ and then by $`g`$, taking $`m_i=u m'_i`$, to obtain (19).
