# A restriction on one frequency band

## 1. Setup

Use the lift block of [One grid](../one-grid/blocks.md#1-arithmetic-of-the-lifts). In this chapter take

```math
A=C r,\qquad
L,U\gtrsim1,\qquad r\to\infty,
```

with $`A,C,r`$ positive integers. We use [the same power conventions](witness.md). Let $`F`$ be a square-integrable function on the units modulo $`A`$ times the positive reals, with counting and Lebesgue measures, supported on $`v\asymp_*U`$. Its support in the arithmetic variable lies above some $`J_0`$ unit residues modulo $`r`$. Suppose each of these residues has at least $`Z`$ witnesses as in [the counting estimates](witness.md#1-a-single-witness), with parameters $`D,J`$ there.

Use the operator

```math
T F(w,u)=\sum_{\substack{m\asymp_*L\\ (m,A)=1}}
c_m F(m w,m u/L),
  \qquad |c_m|\lesssim1.
```

We allow two modifications of the output. Recall the isometry using unit characters and the Mellin transform of [One grid §3](../one-grid/blocks.md#3-characters-and-the-real-frequency) with real variable $`\tau`$.

* Apply a smooth frequency cutoff between zero and one, given by a fixed smooth compactly supported function of $`\tau/U_1`$, $`U_1\asymp_* U`$.
* After this optionally remove a spectral set of total character-frequency measure $`\le Y`$, allowing $`Y=0`$. Use counting measure and $`d\tau/(2\pi)`$.

Call the resulting operator $`T_0`$. We will lift the output to any multiple of $`A`$ with multiplicity at most $`d`$, paying a factor at most $`d`$ in squared norm. It suffices here to bound it on $`A`$ itself.

The following bound holds without any additional restrictions on the output.

```math
\|T_0 F\|_2^2
  \lesssim Z^{-1}\big(L\sqrt{D J}+L^2 D J/r\big)
\|F\|_2^2. \tag{1}
```

Indeed each unit multiplier permutes the lifts of any specified unit residue modulo $`r`$ onto those of its multiple. The real dilation by $`m/L`$ costs only a subpower in norm. Apply the triangle inequality in the norm over these lifts and the real variable at each output residue. The vector of these norms is dominated by a subpower times the positive matrix of unit multipliers in $`[1,L H^{o(1)}]`$ modulo $`r`$ applied to the analogous input vector. Use (4) of [the witness estimates](witness.md#3-subtracting-constants). The spectral modifications are contractions.

## 2. Restricting the output

Let $`\mathcal S`$ be an output set at $`u\asymp_*U`$ covered by at most $`n`$ sets, each specifying one residue modulo $`r`$ and an interval of real length $`\lesssim1`$. Let

```math
1\lesssim V\lesssim U,\qquad L/V\gtrsim\sqrt r.
```

Then

```math
\begin{aligned}
  \|1_{\mathcal S} T_0 F\|_2^2
    \lesssim
    \left(
    \frac{(1+Y^2)L^2 n J_0}{V r^2}
    +\frac{L V}{Z}\left(\sqrt{D J}+\frac{D J}{\sqrt r}\right)
    \right)\|F\|_2^2.
\end{aligned} \tag{2}
```

First consider the removed spectral part. The kernel of this removal, including the smooth cutoff, has absolute value at most $`\lesssim Y/(\varphi(A) U)`$ between the input and output annuli of the spectral operation. This uses the unit normalizations and the two logarithmic half-powers, since $`TF`$ is supported at $`u\asymp_*U`$. Also $`\|TF\|_1\lesssim L\|F\|_1`$, and

```math
|\operatorname{supp} F|\lesssim \frac{\varphi(A)}{\varphi(r)} U J_0,
  \qquad
|\mathcal S|\lesssim \frac{\varphi(A)}{\varphi(r)} n.
```

It follows by Cauchy on the input that this part costs at most

```math
\lesssim \frac{Y^2 L^2 n J_0}{U r^2}\|F\|_2^2
```

in the restricted squared norm. This suffices.

For the smooth cutoff alone use its kernel in the real variable, bounded on the annuli by

```math
\lesssim_j \frac{U_1}{U}
  \left(1+U_1|\log(u/u')|\right)^{-j}
```

for each fixed $`j>0`$. Thus absolute kernel integrals in either variable are $`\lesssim1`$ and the part with $`|u-u'|`$ exceeding a sufficiently large subpower is negligible to any fixed power in operator norm. For the latter claim use a diagonal choice of subpower and the derivative order, first keeping each order fixed, and apply Cauchy with the absolute kernel. This error can be taken small enough for (2) because the uncropped map has polynomial norm. The cutoff preserves the arithmetic coordinate throughout.

Partition the input and output annuli into bins of length $`U/V`$. Each has $`\lesssim V`$ bins. Let $`n_s`$ be the number of residue classes modulo $`r`$ used in an output bin $`s`$, so $`\sum_s n_s\lesssim n`$. This uses the covering assumption since $`U/V\gtrsim1`$.

For each input bin $`t`$ and output bin $`s`$ the contributing multipliers $`m`$ lie in an interval $`I`$ of length $`\lesssim L/V`$. Indeed $`m/L=v/u'`$ with $`v`$ in bin $`t`$, $`u`$ in bin $`s`$ and $`|u-u'|\lesssim1`$ after trimming the kernel. The one-sided real bounds and $`v,u'\asymp_*U`$ give the claimed length. Take the input norm vector of §1, using only bin $`t`$. As there the output norm in bin $`s`$ of this part is bounded by the norm of the positive matrix $`T_I`$ of [the witness estimates](witness.md), applied to that vector and restricted to the $`n_s`$ output residues, up to subpowers. We have used the triangle inequality over the terms with individual dilations and the bounded kernel norm.

The constant part of this positive matrix, restricted at the input to $`J_0`$ residues and at the output to $`n_s`$ residues, has squared norm at most

```math
\lesssim (L/V)^2 J_0 n_s/r^2.
```

This follows directly since its matrix entries are the number of unit multipliers in $`I`$ divided by $`\varphi(r)`$. For the other part omit the output restriction and use (5) of the witness estimates, with length bound $`\lesssim L/V`$. Combining the parts, the squared norm on this pair of bins is thus bounded up to subpowers by

```math
\left(
  \frac{L^2 J_0 n_s}{V^2 r^2}
  +\frac L{V Z}\left(\sqrt{D J}+\frac{D J}{\sqrt r}\right)
\right)\|F_t\|_2^2,
```

where $`F_t`$ is the restriction to the input bin.

Use Cauchy over the input bins at a cost $`\lesssim V`$, then sum the squared bounds over output bins. This gives (2).

## 3. The scalar one-witness version

For $`A=r`$ and input supported on one specified witness, with no output restriction, we can replace (1) by

```math
\|T_0 F\|_2^2
  \lesssim L(1+L J/r)\|F\|_2^2. \tag{3}
```

This follows by the proof of (1) with the single-witness bound (1) of [the counting estimates](witness.md#1-a-single-witness). The spectral changes can be any contractions in this case as well.
