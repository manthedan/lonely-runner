# Bounded families of translated gcd masks

[Main results and proof index](README.md)

Let $`y`$ be uniform modulo $`s`$, and let $`f(y)`$ be any complex function depending only on

```math
\big(\gcd(y-z_j,s)\big)_{1\le j\le K}
```

for fixed residues $`z_j`$. For $`H\to\infty`$, uniformly in $`s`$ and all units $`r`$ modulo $`s`$,

```math
\left\|\mathbb E_{0\le m<H} f(y+mr)-\mathbb E_y f\right\|_2^2
  \le o_K(1)\|f\|_2^2. \tag{1}
```

This generalizes [the cyclic lemma §1](cyclic.md#1-a-projected-center) to arbitrary combinations of a bounded number of translated gcd masks. The relative estimate holds even if $`f`$ is supported on a very sparse set.

Decompose the Fourier transform by exact character order $`b`$. On bounded orders $`b>1`$ the averaging multiplier is uniformly small by the geometric sum. For large $`b`$ take the largest prime power $`p^e\Vert b`$, which tends to infinity with $`b`$. Hold fixed all character components away from $`p`$ while varying the unit numerator $`a`$ in the character $`y\mapsto e(ay/p^e)`$ at $`p`$. The resulting Fourier coefficient vector on the units modulo $`p^e`$ lies in the span of the $`K`$ vectors

```math
a\mapsto e(-a z_j/p^e),\qquad 1\le j\le K.
```

Indeed fix the values of $`y`$ away from $`p`$ and consider the remaining function of $`y\bmod p^{\nu_p(s)}`$. It is a linear combination of indicators of simultaneous prescribed valuation conditions at the $`z_j`$. Each such indicator expands by differences of nested residue tests, and each intersection of tests is either empty, universal, or a single residue class at one of the $`z_j`$. Its Fourier coefficient at primitive order $`p^e`$ has the indicated form. Averaging against the other character components does not change the span.

For any vector $`F`$ in this span,

```math
\max_a |F(a)|^2\le 2K \mathbb E_a |F(a)|^2. \tag{2}
```

To see this, group the $`z_j`$ by residue modulo $`p^{e-1}`$. The groups are orthogonal on units by the Ramanujan sum. Within a group keep $`d`$ distinct residues modulo $`p^e`$. For $`d\le p/2`$ the normalized Gram matrix has diagonal one and off-diagonal $`-1/(p-1)`$, so its least eigenvalue is at least $`1/2`$. Cauchy thus gives the bound $`2d`$ for the squared supremum to mean square ratio. For $`d>p/2`$ the absolute value is a function of $`a\bmod p`$ alone, giving the bound $`p-1<2d`$. Combine by weighted Cauchy and orthogonality, proving (2).

For the fixed other components the squared averaging multiplier is

```math
\left|\mathbb E_{0\le m<H}e\big(m(\alpha+ra/p^e)\big)\right|^2
```

for fixed $`\alpha`$. Averaged over the units $`a`$ this is $`O(H^{-1/2}+1/\varphi(p^e))`$. Indeed use the geometric sum outside distance $`H^{-1/2}`$ of an integer and bound the number of numerators in the remaining arc by $`2p^e H^{-1/2}+2`$. Together with (2) this bounds the averaged energy on that block by a uniformly vanishing multiple of its original energy. Sum over the blocks and orders to prove (1).

The argument is confined to bounded families. For $`s=p`$ prime and $`K=p`$, the translated gcd data distinguish all residues. Taking $`f(y)=e(y/p)`$ and $`r=1`$ with $`p/H\to\infty`$ shows the obstruction to an unrestricted version.
