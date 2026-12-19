# Excluding mixed circuits and identifying the mixture

[Results](README.md) · [The extension rule](extension.md)

## 1. Mixed circuits

Use [the limiting matroid and extension rule (5)](extension.md#2-a-matroid-allowing-parallel-elements). Fix an atom $`a\in(0,1)`$ of total intensity $`m>0`$ and restrict to it. The extension rule still applies. Put $`q=1/a`$. In this section an index $`j`$ denotes one observation, ignoring colors. Let $`m_j`$ be its intensity at the fixed frequency.

We adapt the [spectral weights for circuits](../panel-spectrum/profiles.md#2-spectral-weights-from-the-events) directly to boundedly many parallel elements. Let $`x=(x_1,\ldots,x_n)`$ range over ordered independent tuples. Use a probability expectation $`\mathbb E_n`$ obtained by summing over these tuples, integrating over the record, and dividing by $`m^n`$. This normalization is correct by successive applications of (5). Include also expectation on the auxiliary event space at that record. Set

```math
\epsilon_i=q\mathbf1_{A_{x_i}}-1,\qquad
U_z=(q\mathbf1_{A_z}-1)/\sqrt{q-1},\qquad
Y_j=\sum_{\substack{z\notin\operatorname{cl}(x)\\z\text{ in }j}} U_z,
  \qquad
M_j=\frac1n\sum_{i:x_i\text{ in }j}\epsilon_i.
```

For $`z,z'`$ outside the closure and a subset $`I`$ of indices,

```math
\mathbb E_*\left[U_z U_{z'}\prod_{i\in I}q\mathbf1_{A_{x_i}}\right]
  =\mathbf1_{\{z'\in\operatorname{cl}(x_I,z)\}}, \tag{6}
```

where the expectation is on the auxiliary space alone. Indeed conditioning on the indicated events preserves the single probabilities. The new events are independent or identical according to the rank increment. For identical or parallel $`z,z'`$ the right side is always one. In the other cases it is identically zero or $`\mathbf1_{\{D\subseteq I\}}`$ for a nonempty $`D`$, where $`x_D,z,z'`$ form the unique circuit in the independent tuple $`x,z`$ with $`z'`$ adjoined. Thus inserting $`\prod_{i\in J}\epsilon_i`$ in place of the product on the left of (6), for nonempty $`J`$, gives precisely the indicator of this circuit with $`D=J`$, by expansion. For $`I`$ empty in (6), two points from one observation contribute only when identical. Hence $`\mathbb E_n Y_j^2=m_j`$ by (5).

Write $`C_r(j_1,\ldots,j_r)`$ for the expected number of ordered circuits with entries in the prescribed observations, allowing repeated observation indices. For $`l\ge1`$ fixed and $`n\to\infty`$,

```math
\mathbb E_n\left[Y_jY_k\prod_{i=1}^l M_{j_i}\right]
  \longrightarrow m^{-l} C_{l+2}(j_1,\ldots,j_l,j,k). \tag{7}
```

Indeed the terms with repeated anchor indices contribute $`O_l(1/n)`$ with constants depending also on $`q,m`$, by boundedness of each $`\epsilon_i`$ and Cauchy–Schwarz on $`Y_j,Y_k`$. Each choice of distinct indices gives the circuit just described. The $`n-l`$ unused anchors are successive independent extensions of it. Conversely every such extension gives the required term since both $`z,z'`$ stay outside the closure of the anchor tuple. By (5) their contribution is the multiplier $`m^{n-l}`$ on the circuit count. There are $`(n)_l`$ choices and the normalization is $`n^l m^n`$, proving (7).

Taking all four indices equal in (7) gives $`\mathbb E_n(Y_j M_j)^2\to0`$ by [individual independence](extension.md#3-the-individual-observations). For any $`j,k`$,

```math
\lim_n \mathbb E_n(Y_j M_k)^2
  = \lim_n \mathbb E_n(Y_j M_j)(Y_k M_k)=0.
```

Both limits are the same by permutation of an ordered four-circuit, and the second vanishes by Cauchy–Schwarz. All terms on the left of (7) now tend to zero, pairing one $`M_{j_i}`$ with $`Y_j`$, bounding the other $`M`$ factors and using $`\mathbb E_n Y_k^2=m_k`$. This excludes every circuit of size at least three at the atom. By [the atom reduction](extension.md#3-the-individual-observations) it excludes them on the whole record almost surely.

## 2. The law of the classes

Restore all frequencies and colors. Write $`i`$ for an observation with a specified color, with intensity $`m_i`$ in the whole limit. Write $`\mathcal T`$ for the nonempty sets of such indices that contain at most one index from each observation. Each parallel class has exactly one type $`T\in\mathcal T`$, the set of indices occurring in it. Let $`N_T`$ count classes of this type. Put

```math
H(z)=\mathbb E\prod_{T\in\mathcal T}(1+z_T)^{N_T}.
```

This function is entire in the finitely many variables by the exponential moments in [the individual observations](extension.md#3-the-individual-observations).

For each $`i`$, put $`a_i(T)=\mathbf1_{\{i\in T\}}`$. We claim the directional derivative satisfies

```math
D_{a_i}H=m_i H. \tag{8}
```

Each mixed derivative of $`H`$ at zero counts ordered tuples of distinct classes of prescribed exact types. Such a tuple can be summed as a tuple of points by taking the first point in each class in the fixed order. Its weight may test the **whole** selected classes. To justify this use of (5), whenever the chosen representatives survive the sampling in (4), all their parallel elements survive too, since their events agree. Their classes are recognized inside $`K`$ from the induced data. The derivation of (5) using the sampled test therefore works unchanged for weights on those classes, by the same argument as [testing the closure](../divisor-profiles/absence.md#2-testing-the-closure). This argument can use the reciprocal $`d(S)^{-s}`$ directly by nonnegative tests in (4), with (5) obtained by monotone convergence. All tuple counts in question have finite expectation.

By §1 the closure is precisely the union of the chosen classes. Thus appending a point of index $`i`$ outside it counts once each other class whose type contains $`i`$. Formula (5) gives (8) on every Taylor coefficient, proving it everywhere.

Put $`a_*(T)=|T|`$ and $`m_*=\sum_i m_i`$. Adding (8) and integrating gives $`H(z+L a_*)=e^{Lm_*}H(z)`$. For $`L>0`$ tilt the count law by the probability density

```math
e^{-Lm_*}\prod_T (1+L|T|)^{N_T}.
```

Under the resulting expectation $`\mathbb E_L`$ we have

```math
H(z)=\mathbb E_L\prod_T
  \left(1+\frac{z_T}{1+L|T|}\right)^{N_T}. \tag{9}
```

The random vector with coordinates $`N_T/(1+L|T|)`$ under this tilt is tight since its mean vector is $`(\mathbb E N_T)_T`$, by differentiation at zero. Along a subsequence $`L\to\infty`$ take a distributional limit $`\Lambda\ge0`$. For $`-1\le z_T\le0`$ the product in (9) is bounded by one and its difference from $`\exp(\sum_T z_T N_T/(1+L|T|))`$ tends to zero in probability by tightness and the expansion of the logarithm. Consequently

```math
H(z)=\mathbb E\exp\left(\sum_T z_T\Lambda_T\right).
```

This identifies the count vector by its probability generating function as a mixture of **independent Poisson counts** of means $`\Lambda_T`$. The individual counts $`\sum_{T\ni i}N_T`$ are Poisson of mean $`m_i`$. In the mixture their variance equals their mean plus $`\operatorname{Var}(\sum_{T\ni i}\Lambda_T)`$, so almost surely

```math
\sum_{T\ni i}\Lambda_T=m_i\quad\text{for every }i.
```

This proves the shifted theorem, including the assertion about the parallel classes in the limiting records.
