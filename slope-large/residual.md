# Sums at a bounded residual denominator

[Main results and proof index](README.md)

Use $`J,V,b,\gamma,C_0,Q,\Lambda,R_0`$ as in [the lift estimate](lifts.md#2-the-signed-count), with $`q,L`$ fixed. The sparse list $`W`$ is on scale $`M`$ as in [the earlier conditional pair theorem](../slope-palm/README.md#1-statement). Here we use only the shape assumptions, the sparsity and the growing shortest length of $`\Lambda`$. For each second label $`w`$ put

```math
g=(w,V),\qquad
g_*=(g,\gamma),\qquad
\beta=g/g_*,\qquad \delta=\gamma/g_*,\qquad
A=V/g=C_0\delta/\beta,\qquad w_1=w/g.
```

In particular $`(\beta,\delta)=1`$, $`\beta\mid C_0`$ and $`\delta\mid\gamma`$. At fixed $`v,J,\beta`$ each divisor $`\delta`$ gives at most one $`g`$.

## 1. The normalized average

Fix a bounded value of $`\beta`$. Use the single signed translation perpendicular to a shortest vector of $`\Lambda^*`$ as in [the ratio estimate](../slope-palm/ratio.md#1-fourier-expansion), along with $`S_v(r)`$ for unit $`r\bmod V`$ at the corresponding anchor. Write $`R=V/N=Q\gamma`$. For the displacement cutoff $`D_0=C_1M/(qN)`$ set

```math
\mathcal A_g(w_1)=
  \frac1R\sum_{\substack{1\le |d'|\le D_0/(Jg)\\(d',A)=1}}
\ \sum_{\substack{r\bmod V,\ (r,V)=1\\r d'\equiv w_1\bmod A}}
S_v(r).
```

Let $`x_g=N^{-1}\#\{w\in W:(w,V)=g\}`$. For any collection of these $`g`$ we claim

```math
\frac qN\sum_g\sum_{\substack{w\in W\\(w,V)=g}}
|\mathcal A_g(w/g)|
  \ll_{\beta,J} \left(\sum_g\frac1{\delta}\right)^{1/4}+o(1). \tag{1}
```

If $`\delta`$ stays bounded as well, the left side is $`o(1)`$. The bounds are uniform on retained anchors, with the limits taken first at fixed $`q,L,J,\beta`$ and fixed bounds for the other parameters. The implied constant in (1) is independent of $`q,L`$. Only $`g`$ with a nonempty displacement sum matter.

## 2. Congruences and the ratio box

Expand $`S_v`$ as in [the lift proof](lifts.md#3-proof-of-the-lift-bound) using the single translation. The summation indices satisfy

```math
1\le |u|\ll Q/q,\qquad 1\le|d'|\ll Q\delta/(\beta q).
```

Truncate the dual frequencies at $`R_0^{\epsilon/2}`$ as there. The total error per $`\mathcal A_g`$ is $`O(R_0^{-2})`$ by the uniform error per frequency sum, since $`g/R=\beta/(Q\delta)`$. Each $`w`$ occurs in just one such average.

As in [the original composite argument](../slope-palm/composite.md#3-averaging-the-lifted-sum), unit conditions at primes of $`A`$ are automatic for unit $`w_1`$. At primes $`p\mid V`$ dividing neither $`A`$ nor $`\beta`$, the condition costs only a scalar $`1-1/p`$. Indeed all of the $`p`$-part of $`V`$ divides $`\gamma`$, so $`S_v`$ is independent of that coordinate by its expansion through $`C_0`$. Impose the remaining unit conditions by inclusion-exclusion with squarefree $`\ell\mid\beta`$ coprime to $`A`$. Each such term gives zero or $`g/\ell`$ times that common scalar times an additive character of $`w_1\bmod A`$, of index

```math
\frac{\ell\delta\eta_\xi u}{\beta}\,
\overline{\ell d'}\pmod A. \tag{2}
```

The first factor must be integral. This follows on writing $`r=\ell t`$ and summing over the $`g/\ell`$ lifts of $`t\equiv w_1/(\ell d')\bmod A`$.

Fix a dyadic height $`h`$ for the reduced ratios $`a_i/c_i=u_i/d_i'`$ and a dyadic frequency range $`Z`$ beginning with the unit ball. On extending (2) to all $`w_1\bmod A`$, a surviving tuple in the fourth power has zero signed sum of the indices. Multiply by $`\beta`$, use invertibility of $`\ell,d_i'`$ modulo $`A`$, clear the reduced denominators and cancel $`\delta`$. We get

```math
\sum_i\pm\eta_{\xi_i} a_i\prod_{j\ne i}c_j
\equiv0\bmod C_0/\beta.
```

Multiplication by $`\beta`$ now gives

```math
\beta\sum_i\pm \xi_i a_i\prod_{j\ne i} c_j
\in B^{-\top}\mathbb Z^d.
```

Since $`h\ll R_0`$ and $`\beta`$ is bounded, the shape condition forces exact equality to zero.

The frequency coordinates lie in a box of volume parameter comparable to $`Q Z^d`$ off its first axis, by [the dual basis argument](../slope-palm/ratio.md#1-fourier-expansion). Enlarge its constant so this parameter is at least $`h/\delta`$. Each fixed ratio $`a/c`$ is repeated at most

```math
O\left(\frac{Q\delta}{q h}
  \min(1,h/(\delta |a|))\right)
```

times by the two bounds on $`u,d'`$. The coefficient before counting repetitions is at most a constant times $`Z^{-H}g/(RQ)=Z^{-H}\beta/(Q^2\delta)`$ for any fixed $`H`$.

By [the fourth moment (5)](fourth.md#5-weighted-version) the normalized fourth power mean on residues for this piece of $`\mathcal A_g`$ is

```math
\ll_{\beta,H}
  \left(\frac{Z^{-H}}{qQh}\right)^4
(Q Z^d)^3\frac{h^4}{\delta^2}\min((h/\delta)^2,(h/\delta)^{-\eta})
  =
  \frac{Z^{3d-4H}}{q^4Q\delta^2}\min((h/\delta)^2,(h/\delta)^{-\eta}).
```

We used the character condition only as a necessary condition, so repetitions of one ratio may have different indices.

## 3. Summation

The fourth roots are summable over $`Z,h`$ uniformly in $`\delta`$ on taking $`H>d`$. There are boundedly many $`\ell`$. Each residue has boundedly many representatives $`w_1`$ since $`w/g\ll_J A`$. Hölder and $`A/N=Q\delta/\beta`$ show that a single $`g`$ costs $`O_{\beta,J}(x_g^{3/4}\delta^{-1/4})`$ on the left side of (1), up to the uniform truncation error. Since $`\sum_g x_g\le1`$, a second Hölder proves (1).

With $`\delta`$ also bounded we may discard the tail of $`h`$ uniformly by the same computation. Use the original untruncated sum at each fixed height, with negligible change from Fourier truncation. Any contribution at a ratio $`a/c`$ requires a bounded $`Bj`$ with

```math
b j/\gamma\equiv u r\bmod C_0,\qquad
d'r\equiv w_1\bmod A.
```

Since $`d'`$ is invertible modulo $`C_0/\beta`$, this gives

```math
c\, b j/\gamma\equiv a w_1\bmod C_0/\beta,\qquad
\beta c\,b j=a\delta\, w+i V
```

for a bounded integer $`i`$.
By [the fixed-height progression argument](../slope-palm/ratio.md#3-fixed-heights) this happens for $`o(N)`$ labels, uniformly for bounded coefficients. At each such label the fixed ratio contributes $`O(1)`$ by the repetition bound, at most $`g`$ lifts and the growing shortest length of $`\Lambda`$. This proves the claimed vanishing when both residual parameters are bounded.
