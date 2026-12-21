# An incidence bound outside rational neighborhoods

[Main results and proof index](README.md)

Use $`Y=NH`$ and $`N=H^{\omega(1)}`$. Throughout $`\lesssim`$ denotes losses $`H^{o(1)}`$. For fixed large $`A`$ let

```math
\mathfrak M_A=\bigcup_{1\le q\le H^A}\bigcup_{\substack{a\bmod q\\(a,q)=1}}
  \left\{\theta:\left\|\theta-a/q\right\|\le H^A/(YH)\right\}.
```

Fix $`0<\kappa<1`$, $`B_*>0`$, $`H^{-B_*}\le\mu\le1`$. Let $`f`$ be supported on at most $`\mu N`$ integer labels in $`[cY,CY]`$ of additive energy $`\le N^3 H^{-\kappa}`$, with $`|f|\lesssim1`$. Use $`1\le Q\le H`$, $`X=H/Q`$, and

```math
F(t)=\frac{1}{N}\sum_v f(v)e(vt),\qquad
B_Q(\theta)=\frac1H\sum_{c'X\le h\le C'X} b_h F(h\theta),\qquad
|b_h|\lesssim1,
```

where $`e(t)=\exp(2\pi i t)`$ and $`c',C'`$ are fixed positive constants. Choose integers $`j>40/\kappa`$ and $`A>3j+5`$. We claim

```math
YH\int_{\mathbb T\setminus\mathfrak M_A}|B_Q|^3\ll\mu H^{-\gamma} \tag{1}
```

for some $`\gamma>0`$.

### The incidence calculation

Take a $`1/(YX)`$-separated set of $`K`$ points $`\theta`$ outside $`\mathfrak M_A`$, and a $`1/Y`$-separated set of $`L`$ points $`t`$ anywhere. Count $`I`$ edges $`(\theta,h,t)`$ satisfying $`c'X\le h\le C'X`$ and $`\|h\theta-t\|\le C''/Y`$. For any fixed $`j\ge1`$, if $`A>3j+5`$, then

```math
I^3\lesssim X^2 K^{2+1/j} L. \tag{2}
```

Indeed remove vertices of left degree below $`I/(4K)`$ or right degree below $`I/(4L)`$ iteratively. At least half of the edges remain. Write $`D_1=I/K,D_2=I/L`$. Count paths of $`2j`$ edges starting at one surviving left vertex, allowing repetitions. The successive labels are $`h_1,k_1,\ldots,h_j,k_j`$, where $`h_i`$ is used from left to right. For $`i\ge2`$ impose

```math
(h_i,k_1\cdots k_{i-1})\lesssim X/D_1. \tag{3}
```

This leaves at least a fixed fraction of the left choices at every step. Indeed for each $`h`$ there are $`O(1)`$ possible right vertices. The number of $`h`$ sharing a divisor above $`R`$ with the previous product is at most $`C X\tau(k_1\cdots k_{i-1})/R`$. Choose the implicit factor in (3) to be a large constant times the maximum divisor count for integers at most $`(C'X)^j`$. There are $`\gg_j(D_1 D_2)^j`$ paths.

For a fixed endpoint the ratio $`\prod h_i/\prod k_i`$ is determined. Iterating the edge relations gives

```math
\left\|\Big(\prod h_i\Big)\theta_0-\Big(\prod k_i\Big)\theta_j\right\|
  \ll_j X^{j-1}/Y.
```

Two unequal ratios would give a nonzero integer of size $`O_j(X^{2j})`$ whose product with $`\theta_0`$ is within $`O_j(X^{2j-1}/Y)`$ of an integer. This puts $`\theta_0`$ in the excluded set. Thus the number of label sequences is $`\lesssim X^j`$, by choosing the numerator product and factoring both products.

For fixed labels and endpoint there are $`\lesssim(X/D_1)^{j-1}`$ paths. Here are details about the approximation errors. Replace each edge relation by an exact one on the circle, following the given path forward from $`\theta_0`$ and choosing the nearest inverse branch at backward steps. The exact left vertices differ by $`O_j(1/(YX))`$ from their originals and the right vertices by $`O_j(1/Y)`$, since every multiplier is comparable to $`X`$. Each exact path therefore encodes at most $`O_j(1)`$ of the separated paths with those labels. Distinct possible exact left endpoints are separated by at least $`1/\prod k_i`$ by the displayed identity with zero error, so only one exact endpoint is allowed for the chosen original endpoint. For an exact path of length $`2i-2`$ all possible left vertices are in a translate of the subgroup of order $`k_1\cdots k_{i-1}`$. Multiplication by $`h_i`$ identifies at most $`(h_i,k_1\cdots k_{i-1})`$ of them. At the next step each new left endpoint determines its preceding right vertex. Inducting on the maximum multiplicity of an exact endpoint proves the bound using (3).

Consequently

```math
(D_1D_2)^j\lesssim K X^j(X/D_1)^{j-1}.
```

Using $`D_1\ll X`$ gives (2).

The exclusion used here is valid since $`X\le H`$ and $`A>3j+5`$. All losses are measured against $`H`$, even if $`X`$ stays bounded.

### From incidence to the cubic estimate

A separated set of $`L`$ points at spacing $`1/Y`$ where $`|F|\ge\lambda`$ satisfies

```math
L\lambda^2\lesssim \mu H,\qquad
L\lambda^4\lesssim H\min(H^{-\kappa},\mu^3).
```

These follow from the integrals of $`|F|^2,|F|^4`$ and the sampling inequality $`\sum |P(t_i)|^2\ll Y\int |P|^2`$ for a polynomial of degree $`O(Y)`$. The latter follows by integrating the fundamental theorem of calculus for $`|P|^2`$ on disjoint intervals of length $`\asymp1/Y`$ and using the $`L^2`$ derivative bound. The same argument works for maxima on $`1/Y`$ bins by coloring adjacent bins separately.

Indeed the fourth moment can also use the trivial energy bound $`(\mu N)^3`$. By Cauchy, $`YH\int|B_Q|^2\lesssim\mu H^2`$. The part with $`|B_Q|\le H^{-4}`$ costs $`\lesssim\mu H^{-2}`$ in (1). If no relative power saving holds, take a dyadic level $`\delta\ge H^{-4}`$ attaining normalized cubic mass at least $`\mu H^{-o(1)}`$ on a sequence. Cover that level by a maximal $`1/(YX)`$-separated subset and thin if needed to obtain

```math
QK\delta^3\gtrsim \mu,\qquad K\le H^{13}.
```

This uses $`YH/(YX)=Q`$ and $`\mu/(Q\delta^3)\le H^{12}`$. Decompose the values of $`F`$ on frequency bins of length comparable to $`1/Y`$ by their dyadic maxima down to $`H^{-6}`$, coloring the bins for separation. Summing over the selected $`K`$ points gives a level $`\lambda`$ with $`L`$ such bins and an incidence count as in (2), with

```math
K\delta\lesssim\lambda I/H.
```

The discarded frequencies contribute $`O(KH^{-6+o(1)})`$. Cubing and applying (2),

```math
QK\delta^3
  \lesssim K^{1/j}\lambda^3 L/(QH)
  \lesssim H^{13/j}\min(\mu\lambda,H^{-\kappa}/\lambda,\mu^3/\lambda)
  \le H^{13/j}\mu H^{-\kappa/3}.
```

In the last inequality take the geometric mean with weights $`1/2,1/3,1/6`$. Since $`13/j<\kappa/3`$ we have a contradiction. Either sign in the exponential is allowed.
