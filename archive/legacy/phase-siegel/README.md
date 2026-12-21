# Mean counts for the two lattices of a real recurrent coset

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

[Short dual rows](../phase-returns/README.md) gave a mean count exactly proportional to real frequency length. Here we identify the constant, including finite congruences, and recover a mean count in the original lattice. As an application, a product of primes of agreement in the singular pair experiment gives a lattice with no short vector up to a growing power of the primes. This allows simultaneous counting modulo products of many smaller primes.

## 1. The lattices

Use the ordinary law in [Short dual rows](../phase-returns/README.md#1-setting). In the ordered full extension of a stationary all-prime process with product factorial pairs, select by index a positive-rate coset of a real recurrent class. Use fixed positive rate thresholds for the class and coset and fixed rational dimension $`r\ge2`$, conditioning on an event of positive probability. Write $`X`$ for the process with ordering, $`\omega`$ for its real ergodic component and $`D_t X`$ for simultaneous real and finite dilation by a positive rational $`t`$. The lattice of the marked coset is

```math
\Gamma=\{v\in U:v\in K_\ell\text{ for every finite place }\ell\},
```

in the realification of the rational direction space $`U`$. Use the intrinsic [local modules and body](../tight-erosion/windows.md#1-local-shapes) $`K_\ell,K_\infty`$, physical evaluation $`L`$ and drift $`u`$ with $`Lu=1`$.

In the quotient $`U_{\mathbb R}/\mathbb R u`$ take Euclidean coordinates carrying the covariance of uniform measure on $`K_\infty`$ to the identity matrix. Use any measurable choice. Write

```math
\Lambda=\{(Lv,\bar v):v\in\Gamma\}\subset\mathbb R^r,
  \qquad \Delta=\operatorname{covol}(\Lambda).
```

Bars use those Euclidean coordinates. The dual lattice $`\Lambda^*`$ consists of the pairs

```math
(\xi_w,b_w),\qquad \xi_w=wu,\quad b_w=w-\xi_w L,
  \qquad w\in\Gamma^*,
```

where $`b_w`$ acts on the quotient. We also write $`w`$ for its pair, and use Euclidean norms. For any nonzero lattice vector its first coordinate is nonzero, on either side, by injectivity of $`L`$ and the [independence of the drift coordinates](../prime-hidden/tubes.md#3-splitting-into-rational-cosets).

## 2. Mean counts

Use any event $`E`$ of components in the [allowed sigma field](../phase-returns/scaling.md#1-allowed-tests), with no dependence on a row. Here $`a_B`$ is the [overlap statistic](../phase-returns/README.md#1-setting). The event $`a_1>\delta`$ itself is allowed and these events exhaust the law.

**Theorem 1.** For every nonnegative Borel function $`f`$ on $`\mathbb R^r`$ radial in the last $`r-1`$ coordinates,

```math
\begin{aligned}
  \mathbb E\left[1_E\sum_{w\in\Lambda^*\setminus\{0\}}f(w)\right]
  &=\mathbb E[1_E\Delta]\int_{\mathbb R^r} f,\\
  \mathbb E\left[1_E\Delta\sum_{v\in\Lambda\setminus\{0\}}f(v)\right]
  &=\Pr(E)\int_{\mathbb R^r} f.
\end{aligned} \tag{1}
```

In the first line $`\mathbb E[1_E\Delta]<\infty`$ whenever $`E`$ implies $`a_1>\delta`$ for some $`\delta>0`$. More generally the first line permits a weight $`h(\omega,w)`$ given by congruences in the allowed field, replacing $`\Delta`$ on the right by $`\Delta`$ times the fraction of residues. See [the congruence statement](counts.md#1-dual-rows).

## 3. Short vectors at a pair

Use the [singular pair experiment with a residual first point](../phase-prefixes/README.md#1-sampling), with any extra phases allowed there. Denote the first finite label by $`j`$, the displacement by $`(s,a)`$ and use

```math
H=\log\log T,\qquad A=\{H^2\le p\le T:p\text{ prime},\ a\in pK\},
  \qquad K=\widehat{\mathbb Z}.
```

For $`F\subseteq A`$ put $`d_F=\prod_{p\in F}p`$ and

```math
X_F=D_{1/d_F}(X-j_F),
```

where $`j_F`$ represents $`j\bmod d_F`$ and only the finite labels are translated. Regard $`d_F\Gamma(X_F)`$ in **source** Euclidean coordinates. Write $`\lambda_1`$ for shortest nonzero length.

**Theorem 2.** Fix $`0<\epsilon<1`$ and $`0<\kappa<1/r`$. With probability tending to one, for some $`p\in A`$ with $`\log p\ge\exp((1-\epsilon)H)`$,

```math
\lambda_1(d_F\Gamma(X_F))>p^\kappa
  \qquad\text{for every } F\subseteq A\text{ containing }p. \tag{2}
```

In particular this holds for $`F=A`$. We give a [counting consequence](short.md#2-many-simultaneous-congruences) for dual rows after imposing congruences.

## 4. Checks

Run the [finite checks](check.py) using Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 484 residue counts for simultaneous returns at 121 pairs of lines. The script checks a finite analogue of Poisson summation by exact coefficients on 33 lattices with 2,042 translates. It checks projected subgroups and covariance identities on 7,533 arrays with 32,005 vectors. The real limits and the probability estimates are arguments in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
