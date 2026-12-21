# Every sufficiently broad progression window is sparse

[Statements and proof index](README.md)

Take the notation and the two energy assumptions on $`B`$ from [Broad tests](broad.md). No covering assumption is needed here. Put

```math
D_N=\frac{\sqrt{E_\times(B)\log p}}{N}.
```

Use a real window size $`h=h_N`$ with $`1+D_N=o(h)`$ and $`h\le N`$. This permits all fixed positive powers since $`D_N\le N^{o(1)}`$. Take any arithmetic progression of length $`\lfloor hK\rfloor`$ modulo $`p`$ with nonzero step. Let $`y`$ be uniform in $`\mathbb F_p^\times`$ and put

```math
U=\{1\le i\le hK:\ c+di\in yB\},
  \qquad d\not\equiv0\bmod p.
```

**Theorem.** Uniformly for all these windows as $`(1+D_N)/h\to0`$,

```math
\mathbb E\left(|U|/h-|B|/N\right)^2=o(1),\qquad
\mathbb E E_+(U)^{2/3}=o(h^2).
```

Here $`U`$ is a set of integers. In particular its additive energy is $`o(h^3)`$ in probability. The same assertions apply to the expected normalized tests with any distribution of $`c,d,h`$ independent of $`y`$ supported on the indicated range. This improves the threshold $`h\ge N^{1/2+\epsilon}`$ of the earlier Fourier bound for sparseness in probability.

## 1. Transferring tests on pairs

The first assertion follows from [the interval variance bound](broad.md#3-dilation-moments), which gives variance $`O(hD_N)`$. In fact there is a direct bound on **any** set $`\mathcal E\subset B^2`$ of ordered pairs. Using $`I`$ for the given progression with zero deleted,

```math
\left|
\mathbb E\sum_{(a,b)\in\mathcal E}
1_{\{ya,yb\in I\}}-
  \frac{|I|^2}{(p-1)^2}|\mathcal E|\right|\ll hD_N. \tag{4}
```

Indeed the multiplicity of each ratio $`a/b`$ in $`\mathcal E`$ is bounded by that in $`B^2`$. The same Cauchy–Schwarz argument against the interval correlation discrepancies gives (4). Equivalently the induced unnormalized ordered-pair intensity, scaled by $`h^{-2}`$, is within $`O((1+D_N)/h)`$ in total variation of the scaled original pair intensity $`N^{-2}\sum_{a,b\in B}\delta_{(a,b)}`$. This applies even when the pair selection depends on the window.

For each fixed $`1\le i<j`$, the number of distinct $`a,b\in B`$ with

```math
(j-i)a+ib\in jB
```

is $`o(N^2)`$. Cauchy–Schwarz bounds it by $`|B|^{1/2}E_+(B)^{1/2}`$ using the pair-sum energy of two nonzero dilates and the fourth powers of their Fourier transforms. By (4) the expected number of distinct $`u,v\in U`$ with

```math
(j-i)u+iv\in jU
```

is $`o(h^2)`$. Indeed the affine index map $`u\mapsto (c+du)/y`$ takes each such pair to one of the former pairs. This last estimate holds simultaneously for any fixed finite family of these tests.

## 2. Dense local progressions would give many such pairs

We use the [integer progression criterion](../progressions/README.md#1-separating-the-speeds). If $`|U|\le3h`$ and $`E_+(U)\ge\eta h^3`$ for fixed $`\eta>0`$, there is an integer generalized arithmetic progression of bounded rank and volume $`O_\eta(h)`$ containing $`\gg_\eta h`$ members of $`U`$.
Pick one representation of each member. This gives a subset $`S`$ of density $`\delta\gg_\eta1`$ in a box

```math
\prod_{\ell=1}^r[0,L_\ell)\cap\mathbb Z^r.
```

The affine map to the progression is injective on $`S`$. For any fixed large integer $`J`$, take all nonzero steps $`w`$ with $`0\le w_\ell\le L_\ell/J`$. There are $`\gg_{\eta,J} h`$ choices. For each step use the lines $`z+t w`$ for $`0\le t\le J`$, with initial $`z`$ ranging over the box with intervals $`[-L_\ell,L_\ell)`$. Every point of $`S`$ is reached at each index $`t`$. Thus the mean number of visits as $`z`$ varies is $`(J+1)\delta/2^r`$. Take $`J`$ sufficiently large in terms of $`\eta`$. A positive fraction of the lines have at least three visits.

Such three visits produce a distinct pair $`u,v\in U`$ satisfying the last test of §1 with $`1\le i<j\le J`$, by using the first and last visits as endpoints and an intermediate one as the interior point. The pair and the two visit indices determine a line, because the two index vectors are unique on $`S`$ and the integer box is torsion-free. Hence $`\gg_\eta h^2`$ pairs meet at least one test from this fixed finite family.

It follows that $`E_+(U)=o(h^3)`$ in probability by §1 and $`\Pr(|U|>3h)=o(1)`$. Since $`|U|/h-|B|/N\to0`$ in $`L^2`$ and $`|B|\le2N`$, the variables $`|U|^2/h^2`$ are uniformly integrable. Using $`E_+(U)\le|U|^3`$ gives the asserted expectation bound.
