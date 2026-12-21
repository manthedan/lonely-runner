# A cyclic estimate for one speed

[Main results and proof index](README.md)

Here we give a separate elementary proof of the [single-speed estimate](projection.md#4-a-separate-bound-for-one-speed). Use the notation of [(6)](projection.md#1-repeated-centers).

## 1. A long cyclic average

We use the unit symmetry of the [cyclic calculation](../period-two/cyclic.md#1-a-projected-center). If $`f`$ is a function of $`\gcd(k,a)`$, with $`k`$ uniform modulo $`a`$, then for every block $`J`$ of $`m`$ consecutive integers and $`0<\epsilon<1/4`$,

```math
\left\|\sum_{j\in J}(f(k+j)-\mathbb E f)\right\|_2
  \ll_\epsilon m^{1/2+\epsilon}\|f\|_2. \tag{7}
```

Indeed Fourier coefficients are constant on characters of each order $`b\mid a`$ by the unit action. By Parseval we need only bound the mean of the squared geometric sum over reduced numerators of each $`b>1`$. Write $`e(x)=\exp(2\pi i x)`$.

If $`b\le m`$, remove complete periods and use orthogonality over all residues. This gives

```math
\frac1{\varphi(b)}\sum_{\substack{0<r<b\\(r,b)=1}}
  \left|\sum_{j\in J}e(rj/b)\right|^2
  \le\frac{b^2}{\varphi(b)}\ll_\epsilon m^{1+\epsilon}.
```

If $`b>m`$, the fraction of reduced numerators with $`\|r/b\|\le u`$ is

```math
\le 2u+O\left(\frac{\tau(b)}{\varphi(b)}\right)
  \ll_\epsilon u+b^{-1+\epsilon}
```

by inclusion-exclusion. Here $`\tau`$ counts divisors, and we used $`\tau(b)\ll_\epsilon b^{\epsilon/2}`$ and $`b/\varphi(b)\le\tau(b)`$. The sum has magnitude $`O(\min(m,1/\|r/b\|))`$. Use the preceding fraction first up to $`1/m`$ and then on doubling ranges starting there. The squared mean bound is $`O_\epsilon(m+m^2b^{-1+\epsilon})`$, proving (7).

## 2. Long rows without a divisor loss

Fix $`v`$ with $`L=d/N\ge1`$. We show

```math
\|Y_v-\mathbb E Y_v\|_2
  \ll_{R,\epsilon} N^{-1}L^{-1/2+\epsilon}. \tag{8}
```

Write $`ax=k+z`$ with $`k`$ uniform modulo $`a`$ and $`z`$ independently uniform in $`[0,1)`$. Conditional on $`z`$, substitute $`m=k+j`$ in (6). Each interval choice gives an integer interval

```math
J_l=\{j\in\mathbb Z:z-j\in L I_l\}
```

inside a common range of length $`O_R(L)`$. The conditional mean of $`Y_v`$ differs from $`d^{-1} L\sum_l|I_l|\mathbb Ef_l`$ by $`O(1/d)`$, since $`\sum_l f_l\le1`$ pointwise.

Partition each $`J_l`$ into maximal aligned dyadic blocks of integers, using blocks $`[b m,(b+1)m)\cap\mathbb Z`$ with $`m`$ a power of two. At each length $`m`$ there are at most two blocks per $`l`$, since any block whose sibling is also inside the interval belongs to a larger block there. For each block $`D`$ used at this length define $`f_D=\sum_{l:D\text{ used in }J_l}f_l`$. Then

```math
0\le f_D\le1,\qquad \sum_{|D|=m} f_D\le 2,\qquad
\sum_{|D|=m}\|f_D\|_2\ll_R\sqrt{L/m}.
```

The last bound is Cauchy–Schwarz since only $`O_R(L/m)`$ different blocks of that length occur.

Apply (7) at each block with the corresponding $`f_D`$. The conditional $`L^2`$ norm after subtracting the conditional mean is at most

```math
\frac{C_{R,\epsilon}}d
\sum_{m\ll_R L,\ m\ \mathrm{dyadic}}
m^{1/2+\epsilon}\sqrt{L/m}
  \ll_{R,\epsilon}\frac{L^{1/2+\epsilon}}d.
```

The estimate is uniform in $`z`$. With the bound on the conditional means this proves (8).
