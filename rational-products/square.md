# A square estimate with primitive numerators

[On the arcs](ordinary.md) · [Two short multipliers](ratios.md)

We retain the scales of (7)–(9), in particular $`Q=P S`$, $`1\lesssim S\le N^{3/8+o(1)}`$, $`W\asymp_*1/(N Q)`$. Here $`q=q(t)`$ is a measurable assigned denominator. The diagonal conventions of [Small amplitudes](diagonal.md#1-the-two-parameters) hold, so $`D=N^{o(1)}`$ but polynomial divisor bounds cost only $`D^{o(1)}`$.

**Lemma 2.** Use a list $`V_i`$ for $`i=1,2`$, the corresponding $`F_i`$ of the theorem and arbitrary vectors $`a_m`$ of norm $`\lesssim_D1`$ in a finite dimensional complex Hilbert space. Fix $`\epsilon>0`$ and suppose

```math
D^\epsilon\le L=N^{o(1)}.
```

Restrict the positive multipliers to $`m\asymp P_i`$ with fixed constants. Then

```math
\int_E\left\|
\sum_{m:\ P_i/(m,q(t))\asymp L} a_m F_i(mt)
\right\|^2dt\lesssim_D \frac{P}{N}L^{-1/2}.
\tag{13}
```

The comparison in the sum uses fixed constant multiples, or a subinterval of that range. Negative multipliers work identically by conjugation.

## 1. Changing variables

Write $`F=F_i`$ and put $`f=(m,q)`$, $`m=f n`$, $`q=f r`$. At each point there are $`\lesssim_D1`$ choices of $`f`$, so we estimate the sum of squares for separate $`f\asymp P_i/L`$.

Put $`\eta=10^{-6}\kappa`$. Omit $`f`$ with $`(f,g)>N^\eta`$ for some $`g\in\mathcal G`$. This costs $`\lesssim (P/N)N^{-\eta}`$ in the sum of squared integrals, with the weaker convention relative to $`N`$.
 Indeed the count of these $`f`$ is $`\lesssim P N^{-\eta}`$ by sum over divisors of the subpower many $`g`$. For each $`f`$, Cauchy and Parseval on the individual $`m`$ give $`\lesssim 1/N`$ since $`L=N^{o(1)}`$.

For retained $`f`$, the possible $`r`$ form a set $`\mathcal R_f`$ of cardinality at most $`N^{\eta+o(1)}`$. Indeed

```math
r\asymp_* S,\qquad g/(g,f)\mid r \text{ for some }g\in\mathcal G.
```

We have $`r\lesssim N^{3/8}`$ and $`L_f=P_i/f\asymp L`$. Change variables $`w=N S P_i(t-a/q)`$ with the assigned lift. Then $`|w|\le B`$ for a common $`B\ge1`$ with $`B=N^{o(1)}`$. Choose a Schwartz function $`\psi`$ with smooth compactly supported Fourier transform and $`|\psi|\ge1`$ on $`[-1,1]`$. Writing $`\mathcal U_r`$ for the units modulo $`r`$, the squared integral for this $`f`$ is bounded by

```math
\frac{1}{N S L_f}
\sum_{r\in\mathcal R_f}\sum_{a\in\mathcal U_r}
\int_{\mathbb R}|\psi(w/B)|^2
  \left\|\sum_{\substack{n\asymp L\\(n,r)=1}} a_{fn}
F\left(\frac{n a}{r}+\frac{n}{L_f}\frac{w}{NS}\right)\right\|^2dw.
\tag{14}
```

Here and below keep the indicated multiplier support. Indeed each unit modulo $`r`$ has at most $`f`$ lifts to the assigned denominator $`q`$, giving the displayed prefactor.

## 2. Projection and real transform

Use counting measure on $`\mathbb Z/r\mathbb Z`$ and Lebesgue measure on $`\mathbb R`$. Write

```math
\mathcal F_r(b,\xi)=
  \frac1N\sum_{\substack{v\in V_i\\v=b\bmod r}}
c_{i,v}\,\delta_{v/(NS)}(\xi).
```

Let $`\Pi_r`$ be orthogonal projection onto the unit additive frequencies and, for $`\lambda`$ in a fixed compact interval in $`(0,\infty)`$ covering all values $`n/L_f`$, set

```math
G_{r,\lambda}=\Pi_r(\mathcal F_r *_\xi \phi_\lambda),
  \qquad \phi_\lambda(z)=\lambda B\,\widehat\psi(\lambda B z),
  \quad\widehat\psi(z)=\int\psi(w)e(-wz)\,dw.
```

The sum-integral in (14), before the prefactor, equals

```math
\sum_r r\sum_{b\bmod r}\int_{\mathbb R}
  \left\|\sum_n a_{fn}\lambda_n^{-1}
G_{r,\lambda_n}(n^{-1}b,\xi/\lambda_n)\right\|^2 d\xi,
  \qquad \lambda_n=n/L_f.
\tag{15}
```

Indeed the multiplication by $`n`$ permutes the unit frequencies, commuting with the projection. Plancherel in $`w`$ gives the dilation and kernel in (15). The residue transform with exponent $`+a b/r`$ uses unnormalized forward sums, accounting for $`r`$.

An essential estimate, **summed** over the moduli, is

```math
\sum_r r\int \left(\|G_{r,\lambda}\|_2^2+
  \|\partial_\lambda G_{r,\lambda}\|_2^2\right)d\lambda
  \lesssim_D S.
\tag{16}
```

Indeed the inverse transforms before taking the real derivative in the parameter are

```math
\psi(w/(\lambda B))F(a/r+w/(NS)),\qquad a\in\mathcal U_r.
```

Both the first factor and its derivative are uniformly bounded, with rapid decay in $`|w|/B`$. Cut to $`|w|\le B N^{.01}`$ at negligible error by arbitrary fixed decay. All integration ranges at the distinct reduced fractions in the argument of $`F`$ are disjoint modulo one since the spacing is $`\gtrsim N^{-3/4}`$ and $`S\gtrsim1`$.
 Changing variables now gives at most $`O(NS)\int |F|^2\lesssim_D S`$. No factor $`B`$ occurs on the right of (16).

## 3. Small physical support

We may replace $`G`$ by a function $`\widetilde G`$ supported, for each $`r`$, in a fixed set $`\mathcal C_r`$ of at most $`N^{16\eta}`$ unit cells $`(b,[j,j+1))`$ in the two coordinates. Each cell in the set satisfies

```math
r/(r,b)\ge N^{\kappa/4}
  \quad\text{or}\quad |j|\ge N^{\kappa/4}.
\tag{17}
```

The squared error in (16), measured by the same left side for $`G-\widetilde G`$, will be $`\ll S N^{-\eta}`$. Thus (16) remains true for $`\widetilde G`$, and (15) for the error alone is $`\lesssim S N^{-\eta}`$ by Cauchy–Schwarz over $`n`$, individual changes of variables and the fixed-interval Sobolev bound in $`\lambda`$. Here $`L=N^{o(1)}`$.

To construct this replacement, at each $`r`$ first partition the labels by the unit cells containing $`(v\bmod r,v/(NS))`$. In $`\mathcal F_r`$ discard cells with fewer than $`N^{1-8\eta}`$ labels. The squared norm cost after convolution but before projection is at most $`N^{-8\eta+o(1)}`$ per $`r`$, including the $`\lambda`$ derivative. Indeed the kernels and their derivatives have support of bounded length and squared norm $`O(B)`$. Use the triangle inequality per cell and bounded overlap, then the sum of squared relative populations of discarded cells is at most $`N^{-8\eta}`$. The projection has norm at most one.

Use the formula

```math
\Pi_r=\sum_{s\mid r}\mu(s)P_s,\qquad
P_s f(b)=\frac1s\sum_{j\bmod s}f(b+j r/s).
```

This follows by Möbius inversion on the additive frequencies. Retain only $`s\le N^{6\eta}`$.
 Applied after convolution to a single point mass the squared norm for one $`s`$ is $`O(B/s)`$, including the derivative. The total variation of $`\mathcal F_r`$ is $`\lesssim1`$. Thus this second truncation costs at most $`N^{-6\eta+o(1)}`$ in squared norm per $`r`$. Since $`\sum_r r\lesssim S N^\eta`$, the two errors have the stated total bound.

The retained $`N^{8\eta}`$ or fewer input cells each give at most $`N^{6\eta+o(1)}`$ possible cells after convolution and truncation. If (17) fails, the input cell has residue of order at most $`N^{\kappa/4+6\eta}`$ and real coordinate $`O(N^{\kappa/4})`$. Its labels are multiples of $`r`$ divided by that order. As $`r\asymp_* S`$, they belong to a grid of length at most $`N^{1+\kappa/2+6\eta+o(1)}`$. Their number violates (1). This proves the asserted properties of $`\widetilde G`$.

## 4. A trace bound

For fixed $`r`$ form the nonnegative matrix $`A`$ with columns $`(b,j)\in\mathcal C_r`$ and rows $`(b',j')`$ over all output cells in (15). An entry counts admissible $`n`$ with

```math
n b=b'\bmod r,\qquad |j'-\lambda_n j|\le C
```

for a fixed sufficiently large $`C`$ covering all cell overlaps. Only finitely many rows have nonzero entries. We claim

```math
\|A\|_{\mathrm{op}}^2\lesssim_D L^{1.3}.
\tag{18}
```

Put $`k=\lfloor(\kappa/100)\log N/\log L\rfloor`$, which tends to infinity. In $`\operatorname{tr}((A^* A)^k)`$ count closed alternating walks of length $`2k`$ starting at a column, recording one of the counted $`n`$ at each step. The product $`P_+`$ of multipliers on the forward steps equals the product $`P_-`$ on the reverse steps.

In fact $`(P_+-P_-)b=0\bmod r`$ at the starting cell, and both products are at most $`(C_1 L)^k\le N^{\kappa/50}`$ with a fixed $`C_1`$. This proves equality under the first condition in (17). Otherwise substituting the real relations successively gives

```math
|j-(P_+/P_-)j|\le C_2^k
```

at the starting cell for fixed $`C_2`$, since each real scale and inverse scale is bounded. Multiply by $`P_-`$ and use $`C_2^k=N^{o(1)}`$ and (17).

There are at most $`(C_1 L)^k`$ forward choices, and once their product is fixed there are $`D^{o(k)}`$ reverse choices by selecting successive divisors. For each starting column and all recorded multipliers there are only $`O(1)^{2k}`$ choices for the walk since the unit actions are invertible and the real cells are of unit width. Taking the $`k`$-th root bounds the squared norm by

```math
\lesssim_D L N^{16\eta/k}\le L^{1.3}D^{o(1)}
```

as claimed.

For each input cell use the supremum over $`\lambda`$ of the $`L^2`$ norm of $`\widetilde G_{r,\lambda}`$ on that cell. These numbers have squared sum over cells, then over $`r`$ with weight $`r`$, bounded by $`\lesssim_D S`$ by (16) and Sobolev. The $`L^2`$ norm of the vector sum in (15) on each output cell is bounded by the corresponding row applied to these numbers, up to a factor $`D^{o(1)}`$, by the triangle inequality and change of real variable. Therefore (15) is at most $`\lesssim_D S L^{1.3}`$, including the discarded error. Substituting in (14) and summing over the $`O(P_i/L)`$ possible $`f`$ gives $`\lesssim_D (P/N)L^{-.7}`$ before the negligible initial error. This proves (13).
