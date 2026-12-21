# Lattices and dilation

[Results](README.md) · [Frequency estimates](frequency.md)

## 1. Hidden positions

Fix the index and dimension in [Theorem 2](README.md#2-exact-mean-values). Use [components and the coordinate construction](../finite-blocks/components.md). In a component $`\omega`$ for translations of $`F`$ write $`w`$ for the rate of the coset in question, per unit volume of $`G`$. It is unchanged by positive rational dilations. Put

```math
H=(U\otimes\mathbb R)\times\ker\lambda,\qquad
\iota(v)=(v_\infty,Pv_f).
```

On an extension there is a Haar random translate of the lattice $`\{(\lambda(v_f),\iota(v)):v\in U\}`$ of covolume one in $`F\times H`$, fixing the Haar volume $`dy`$ on $`H`$. All members of the coset have their finite position $`z`$ and an attached $`y\in H`$ in this translate. For those with times in $`[0,h)`$, the intensity on this space in the component is

```math
wh\,dz\,\mu(dy)
```

for an absolutely continuous probability $`\mu`$. This probability is intrinsic up to a common shift and transforms by multiplication by $`q`$ up to a shift under

```math
(\omega,h)\mapsto(D_q\omega,qh). \tag{2}
```

The underlying space and drift are unchanged under these identifications. Indeed rational multiplication preserves the rational space, and both the physical and hidden locations multiply by $`q`$.

Use the [local shape construction](../tight-erosion/windows.md#1-local-shapes) on $`\mu`$, here in real dimension $`r`$ and local finite dimension $`r-1`$. At each place use the open set of frequencies where the absolute Fourier transform of the marginal exceeds $`1/2`$. At infinity take the polar body of this set. At each finite place take the subgroup on which all those characters are one. The real body is bounded, symmetric, convex and contains an open neighborhood of zero. Each finite subgroup is compact open by Fourier decay and continuity at zero.

In a rational basis the finite groups equal the standard integral parts $`\ker\lambda_p\cap\mathbb Z_p^r`$ for all sufficiently large $`p`$. Indeed $`u,\lambda`$ have integral entries there, giving an integral splitting into the drift and hidden directions. The marginal of $`\mu`$ is then close in total variation to Haar on the integral hidden part by $`L^1`$ approximation of its density by functions constant on the integral tail and zero outside that tail. Thus the frequency test selects exactly the annihilator of that integral part.

Write $`M_f`$ for the product of the finite groups. Define the squared norm of a real row to be its mean square on the real body for uniform probability, and use the dual Euclidean norm on real vectors. The constructions are measurable using a countable dense family of frequencies at each place and any measurable rational basis. Under (2) the body and $`M_f`$ multiply by $`q`$. Thus $`v\mapsto qv`$ and $`a\mapsto a/q`$ preserve the respective norms from source to target.

## 2. Physical restrictions

Use the additive character $`e_f(z)=\exp(2\pi i\sum_p\{z_p\}_p)`$ on $`F`$, so $`e_f(t)=\exp(2\pi i t)`$ for rational $`t`$. For any $`L=bK`$ with $`b>0`$ rational, let

```math
\begin{aligned}
  \Lambda(L)&=\{v\in U:Pv_f\in M_f,\ \lambda(v_f)\in L\},\\
  \Lambda^\vee(L)&=\{a\in U^*:a|_{\ker\lambda}\in M_f^\perp,\ au\in L\}.
\end{aligned}
```

Here $`a|_{\ker\lambda}\in M_f^\perp`$ means that $`e_f(a y)=1`$ on $`M_f`$. These sets are full real lattices, with

```math
\Lambda(L)^*=\Lambda^\vee(L^\perp),\qquad
L^\perp=b^{-1}K,\qquad
\operatorname{covol}\Lambda(L)=\Delta/|L|. \tag{3}
```

Indeed the finite test before rational restriction in the first line is membership in $`u L+ M_f`$. This compact open subgroup contains $`n K^r`$ and is contained in $`n^{-1}K^r`$ for some positive integer $`n`$. It is the finite closure of the rational vectors it contains by density, and their real lattice lies between $`n\mathbb Z^r`$ and $`n^{-1}\mathbb Z^r`$. Every dual row is therefore rational. Testing integrality of its pairings is exactly testing that its finite character is one on the finite subgroup, giving the dual identity. Indices of nested compact open subgroups are preserved on rational restriction, again by density. Compare with $`K`$ on the physical coordinate through $`L\cap K`$ to obtain (3).

In particular under (2), the new $`\Lambda(K)`$ is $`q\Lambda(q^{-1}K)`$. As $`|q^{-1}K|=q`$, the covolume becomes $`\Delta/q`$ in the new metric. Hence $`h\Delta`$ is invariant as claimed. The transformation of rows $`a\mapsto a/q`$ preserves the hidden finite test and sends $`a u`$ to $`(a u)/q`$.
