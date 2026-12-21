# Nonconstant arithmetic components on the scalar arcs

## 1. Estimate

Take the hypotheses of [the tensor proposition](tensor.md#1-statement). Write $`P_M`$ for subtraction of the arithmetic mean on the unit group $`\mathcal U_M`$ modulo $`M`$. Recall from (5) there that

```math
B\mid b,\qquad q\le H^{8/5},\qquad q\mid z,\qquad
M=B q\mid w=b z.
```

We prove that, uniformly for a fixed $`B`$ and $`|u|\le W`$,

```math
\frac1{H^2}\sum_{q\le H^{8/5}}\frac1q
  \sup_{z:\ q\mid z}
  \left|\sum_{a\in\mathcal U_M}
P_M G_{X,w}(\theta_a)\,P_M G_Y(\theta_a)\right|
  \ll H^{-\eta} \tag{1}
```

for some fixed $`\eta>0`$, where $`\theta_a=a/M+u/(N H b)`$. Here $`P_M`$ acts on the function of $`a`$ including the fixed real shift, and the supremum on an empty set is zero. This suffices for (5) there by the bound $`H^{1+o(1)}`$ for the scalar multiplier sum, $`\lesssim N/q`$ labels per $`q`$, $`b\asymp_*H`$ and the subpower choices of $`B`$ and range of $`u`$.

As in [Blocks §1](blocks.md#1-arithmetic-of-the-lifts), separate the real phases into smooth functions of the normalized multiplier and label. This costs subpower factors, preserves the hypotheses on weights and tests, and uses the same choices for all $`q,z`$ at the given $`u`$. Thus in the rest of this proof take $`u=0`$.

## 2. Summing over one fiber

Split $`n`$ in the $`Y`$ position by $`d=(n,M)`$ and put

```math
\delta=(d,q),\quad s=d/\delta,\quad r=q/\delta,\quad
A=M/d=(B/s)r.
```

As in Blocks, $`s\lesssim1`$ since $`(n,b)\le T`$. Writing $`n=d n'`$ leaves the arithmetic sum $`Y_d`$ on $`\mathcal U_A`$ with multiplier length $`H/d`$ and $`(n',A)=1`$.

For this term sum the first factor over each fiber of $`\mathcal U_M\to\mathcal U_A`$. If $`X_d(a_0)`$ denotes the **sum** of $`G_{X,w}(a/M)`$ on the fiber over $`a_0`$, the inner expression in (1) before absolute values at this $`d`$ is exactly

```math
\sum_{a_0\in\mathcal U_A}
P_A X_d(a_0)\,P_A Y_d(a_0). \tag{2}
```

This holds because the fibers have equal cardinality.

To compute $`X_d`$, at fixed $`x,m`$ use

```math
\sum_{\substack{a\in\mathcal U_M\\a\equiv a_0\bmod A}}
e(m x a/M)=
  \sum_{\substack{\ell\mid d\\(\ell,A)=1}}
\mu(\ell)\,h\,1_{h\mid m x}
e\left(\frac{(m x/h)\bar\ell\,a_0}{A}\right),
  \qquad h=d/\ell. \tag{3}
```

A term with $`h\nmid m x`$ is read as zero. The bar is inverse modulo $`A`$. Indeed expand the unit condition at primes outside $`A`$ by Möbius inversion, write $`a=\ell a'`$ and sum the $`h`$ lifts of $`a'\equiv\bar\ell a_0\bmod A`$ to modulus $`A h`$.

Since $`h\mid w`$ we necessarily have

```math
h\le(m,w)(x,w)\lesssim1.
```

Split by $`t=(h,x)`$ and write $`x=t x',\ m=(h/t)m'`$. Next split by $`j=(m',A)\le (m,w)\le T`$ and write $`m'=j m''`$. This gives the phase $`e(m''x'\bar\ell a_0/A')`$ with

```math
A'=A/j,\qquad (m'',A')=1.
```

Thus up to the coefficient $`\mu(\ell)h`$ the term is a permutation and lift from units modulo $`A'`$, with lift multiplicity at most $`j`$. It has multiplier length $`H t/(h j)\asymp_* H`$. For given $`t,h`$ the label weights on $`x'`$ are independent of $`q`$ and $`z`$, since the selection is just $`x=t x'`$ and $`(h,x)=t`$. The remaining multiplier weights include $`1_{((h/t)j m'',w)\le T}`$.

This use of the condition $`(m,w)\le T`$ allows $`d`$ to be arbitrarily large within its original range. No corresponding condition on $`(n,w)`$ is needed.

## 3. Arithmetic operator bounds

Both terms obtained in §2 have the form, before any permutations and lifts,

```math
\mathcal T_{A_0}F(a)=
  \sum_{(n,A_0)=1}
\psi(n/L)c(n)\, F(n a/A_0),\qquad
F(\alpha)=\frac1N\sum_v f(v)e(v\alpha).
```

Here $`A_0=A'`$ or $`A`$, $`L\asymp_* H`$ or $`H/d`$, and $`c`$ is a bounded function of $`(n,w)`$ or $`(n,b)`$, respectively. The fixed scaling factors in the gcd do not change this description at each fixed $`q,d,z`$. Split signs as needed.

Use the orthonormal character basis on the units for counting measure. Denote the corresponding multiplier by

```math
\lambda_\chi=\sum_{(n,A_0)=1}
\psi(n/L)c(n)\chi(n).
```

For every nonprincipal character of conductor $`f`$ one has

```math
|\lambda_\chi|^2\lesssim
\min(f,L f^{3/8}). \tag{4}
```

These are the two bounds (5), (4) of [Blocks §3](blocks.md#3-characters-and-the-real-frequency) at zero real frequency, absorbing the factor $`(n/L)^{1/2}`$ into the test there. The same argument applies with the present gcd weights. Their expansions use divisors of a polynomially bounded integer and shorten the length. The principal entry is removed by $`P_{A_0}`$, which commutes with the permutation and the lift in §2.

Consequently, writing

```math
\mathcal E_{A_0}(F)=
  \sum_{a\in\mathcal U_{A_0}}|F(a/A_0)|^2,
```

the squared norm after subtraction of the mean is bounded by

```math
\lesssim
\min(A,H A^{3/8})\mathcal E_{A_0}(F). \tag{5}
```

The same bound applies to each term after the lift and coefficient in §2 because $`j,h\lesssim1`$.

## 4. The direct bound

Group $`q\asymp Q,\ d\asymp D,\ r\asymp_* R=Q/D`$ and fix $`s,h,t,j`$. There are subpower many choices, and $`\ell=d/h`$ in (3). For fixed $`r`$, there are $`\lesssim D`$ choices of $`q,d`$ since $`s`$ is fixed. At each $`q`$ use any one $`z`$ for the supremum in (1). All bounds of §3 are uniform in this choice.

For the two fixed Fourier inputs needed in this group we have

```math
\sum_{r}\mathcal E_{A_0}(F)
  \lesssim H(1+R^2/N) \tag{6}
```

for $`A_0=A`$ or $`A'`$. In fact the reduced fractions are distinct as $`r`$ varies, with spacing $`\gtrsim1/(b R^2)`$ by their common denominator factor $`(B/s)/(B/s,j)`$ and $`j\lesssim1`$. Sample on intervals of length $`1/(N b)`$ about these points, with overlap $`\lesssim1+R^2/N`$. Bound each squared point value by a constant times the mean square plus the squared interval length times the mean square of the derivative, using the fundamental theorem of calculus and Cauchy. Sum and use Parseval, noting that all frequencies are $`\lesssim N b`$ and $`\int|F|^2\lesssim1/N`$. This proves (6).

For each position sum its squared norm after mean subtraction with the weight $`1/(H^2 q)`$ from (1). For each group the bound from (5), (6) is

```math
\lesssim \frac D{Q H^2}\min(BR,H(BR)^{3/8})H(1+R^2/N)
  =\min\left(\frac BH,\frac{(BR)^{3/8}}R\right)
(1+R^2/N). \tag{7}
```

Cauchy in (2) and then in the weighted sum suffices if one position saves a fixed power and the other has at most subpower cost.

Suppose no power saving follows. Pass to a subsequence with $`R\asymp_* H^\rho`$, $`0\le\rho\le8/5`$, and a limiting exponent for $`B`$. If $`3/5<\rho\le8/5`$, the second bound in (7) saves a fixed power since

```math
3/8-5\rho/8+\max(0,2\rho-\nu)<0.
```

Thus $`0\le\rho\le3/5`$, and the first bound is $`\lesssim1`$ with a power saving unless $`B\asymp_*H`$.

If $`\rho=0`$ and $`B\asymp_*H`$, in the first position any given residue $`x'`$ modulo $`A'`$ determines $`x=t x'`$ modulo $`A'`$. It therefore allows only subpower many residues of $`x`$ modulo $`b`$ since $`b/(b,A')\lesssim1`$. By (1) of the tensor statement the number of such $`x`$ is $`\lesssim N^{1-\epsilon}`$. Orthogonality over all additive frequencies modulo $`A'`$ gives

```math
\mathcal E_{A'}(F)
  \le \frac{A'}{N^2}
\sum_{c\bmod A'}\left|\sum_{x'\equiv c}f(x')\right|^2
  \lesssim H N^{-\epsilon}.
```

There are subpower many $`r`$ in this case, saving a power in (6). It remains to improve the first position at

```math
B\asymp_*H,\qquad 0<\rho\le3/5. \tag{8}
```

## 5. A large multiplier in the first position

Use the first operator of §3 with (8), so $`A'\asymp_* H^{1+\rho}`$ and $`L\asymp_*H`$. We show that for all sufficiently small fixed $`\eta_0>0`$ the characters satisfying

```math
|\lambda_\chi|\ge\sqrt{A'} H^{-\eta_0},
  \qquad\chi\text{ nonprincipal}, \tag{9}
```

number at most $`\lesssim H^{2J\eta_0}`$ for an integer $`J`$ depending only on $`\rho`$.

By (4), these characters have conductor $`f\gtrsim A' H^{-2\eta_0}`$. Split the divisor expansions as in the proof of (4). There are subpower many conductors $`f\mid A'`$ and terms per conductor. For each fixed $`f`$ the choices of divisors and shortened lengths are independent of the primitive character.

For (9) some such term at length $`L_0\lesssim H`$ satisfies

```math
\left|\sum_n\psi(n/L_0)\chi_*(n)\right|
\gtrsim\sqrt f H^{-\eta_0}
```

with $`\chi_*`$ primitive modulo $`f`$. Fixed constant phases from rescaling have magnitude at most one. By Poisson summation modulo $`f`$ and the primitive Gauss sum, with $`Z=f/L_0`$,

```math
\left|\sum_{h\ne0}\widehat\psi(h/Z)\overline{\chi_*(h)}\right|
\gtrsim Z H^{-\eta_0}. \tag{10}
```

Here $`\widehat\psi(t)=\int\psi(x)e(-tx)\,dx`$. We may restrict to $`|h|\lesssim Z`$ with negligible error by integration by parts and diagonal choice using the fixed derivative bounds. When $`\eta_0<\rho/4`$, $`Z\gtrsim H^{\rho/2}`$. Also $`Z`$ is polynomially bounded for any nonempty original term.

Choose $`J`$ so that $`Z^J\ge f`$ eventually, uniformly here. Sum the $`2J`$-th power of the truncated left side in (10) over all characters modulo $`f`$. The $`J`$-fold product has support in $`0<|h|\lesssim Z^J`$ with coefficients $`\lesssim1`$ by the divisor bound and the fixed number of sign choices per positive factorization. Orthogonality and counting congruent pairs give

```math
\lesssim f Z^J(1+Z^J/f)
  \lesssim Z^{2J}.
```

Thus at most $`\lesssim H^{2J\eta_0}`$ characters satisfy (10). Since each primitive character lifts to a unique character modulo $`A'`$, summing the subpower choices proves the assertion.

On the characters failing (9), excluding the principal character, we improve the first bound in (7) in this position by a factor $`H^{-2\eta_0}`$. For characters satisfying (9), the arithmetic input coefficient at each character for counting measure has absolute value

```math
\lesssim \sqrt{A'/f}\lesssim H^{\eta_0}
```

by the imprimitive Gauss sum computation of [Blocks §5](blocks.md#5-individual-transformed-inputs). By (4) their total squared output norm is at most

```math
\lesssim A' H^{(2J+2)\eta_0}.
```

This includes the subpower costs in §2. On summing with weight $`1/(H^2 q)`$ the result is at most

```math
\lesssim H^{-1+\rho+(2J+2)\eta_0},
```

since there are $`\lesssim Q`$ pairs $`q,d`$ with $`d\mid Bq`$ and $`q\asymp Q`$. Choose $`\eta_0`$ sufficiently small using $`\rho\le3/5`$. This proves the required saving also under (8). By the preceding subsequence argument, a fixed power saving holds in (1), completing the proof.
