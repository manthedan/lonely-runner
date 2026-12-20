# A contraction at one prime

[Results](README.md) · [Components](components.md) · [The frequency spaces](spaces.md)

Work in [the ordered law](components.md#1-rates-and-ordering) with one occupied coset fixed by index. We may condition on any positive-probability component event preserved by translations and rational dilations. Take fixed dimensions by this convention. We call component data preserved if they are unchanged under these transformations, using the rational spaces inside $`F`$. The arguments allow any joint component data from the ordered law.

## 1. A local translation test

Let $`p`$ be fixed. In the component take a finite-dimensional $`\mathbb Q_p`$ vector space $`E`$, a linear map $`B:U\otimes\mathbb Q_p\to E`$ and a nonzero vector $`e\in E`$. Assume these data are measurable and preserved. A rational space tensored with $`\mathbb Q_p`$ is allowed as $`E`$, without a preserved basis.

**Lemma 1.** It is impossible for $`B`$ restricted to $`\ker\lambda_p`$ to be onto on a set of positive probability.

Here $`\lambda_p`$ is the local physical form, and subscripts $`p`$ denote local coordinates. Restrict to the putative event and write $`\sigma_I`$ for the image of $`\mu_I`$ from [the lattice description](components.md#2-the-lattice-of-one-coset) under $`y\mapsto B y_p`$. For any nonzero rational $`t`$ use

```math
d_I=\|\sigma_I-\tau_{te}\sigma_I\|_{\mathrm{TV}},
```

where $`\tau`$ translates a measure and total variation is the mass norm. The statistic ignores common shifts and changes of basis. It is measurable, for instance by taking countably many compact open tests and their finite unions in measurable bases.

Put $`I=[0,1)`$. By additivity of the densities over disjoint intervals and convexity,

```math
\mathbb E d_{[0,p^k)}
  \le \frac{1}{p^k}\sum_{j=0}^{p^k-1}
\mathbb E d_{I+j}
  =\mathbb E d_I. \tag{5}
```

The equality uses stationarity in time, including the preservation of the data. On the other hand invariance by the rational dilation $`p^k`$ gives

```math
\mathbb E d_{[0,p^k)}
  =\mathbb E\|\sigma_I-\tau_{p^{-k}te}\sigma_I\|_{\mathrm{TV}}
  \longrightarrow 2. \tag{6}
```

Indeed the new probability in the dilated component is the image under multiplication by $`p^k`$ up to a common shift. In each fixed component $`p^{-k}te`$ escapes every compact set, so two translates of any one probability become mutually disjoint up to arbitrarily small error. Use dominated convergence.

It follows that $`\mathbb E d_I=2`$ at every such $`t`$. But the hypothesis of surjectivity gives $`\sigma_I`$ a density by (4), projection to one local coordinate and surjectivity there. Taking $`t=p^j`$ with $`j\to\infty`$ gives $`\mathbb E d_I\to0`$ by continuity of translations in $`L^1`$. This proves the lemma.

## 2. No proper preserved subspace

**Lemma 2.** Any measurable preserved rational subspace $`W\subset U^*`$ is either zero or the full dual almost surely.

Suppose there is a positive-probability event of a proper nonzero choice and restrict to it. Put

```math
D=\{v\in U:a v=0\ \text{for every }a\in W\}.
```

At any prime $`p`$ write $`B_p:U\otimes\mathbb Q_p\to W^*\otimes\mathbb Q_p`$ for the evaluation map on $`W`$, and $`e_p=B_p u_p`$. The map is onto with kernel $`D\otimes\mathbb Q_p`$. On the event $`e_p\ne0`$, Lemma 1 implies

```math
\lambda_p|_{D\otimes\mathbb Q_p}=0. \tag{7}
```

Indeed otherwise we could adjust every preimage under $`B_p`$ by a vector of its kernel to meet $`\ker\lambda_p`$.

Almost surely (7) holds at all primes with $`e_p\ne0`$. There is at least one such prime by rational independence of the coordinates of $`u`$ and $`W\ne0`$. There must also be a prime $`l`$ with $`e_l=0`$. Otherwise (7) gives a zero physical value for every element of the nonzero rational subspace $`D`$. We now work in a typical fixed component with such $`p,l`$, so that

```math
u_l\in D\otimes\mathbb Q_l,\qquad
\lambda_l u_l=1,\qquad \lambda_p(D)=0. \tag{8}
```

## 3. Testing the missing local direction

In this component there are arbitrarily large finite sets of distinct $`v\in D`$ with $`\iota(v)`$ in **one fixed compact set** of $`H`$. To see this, take a rational basis of $`U`$ starting with a basis of $`D`$ of size $`d`$. Choose a nonzero multiple $`b`$ of $`u_l`$ over $`\mathbb Q_l`$ primitive in $`\mathbb Z_l^d`$, meaning integral with at least one unit coordinate. For every $`n\ge1`$ and $`0\le j<l^n`$ take the coordinatewise integer representative

```math
a_j\equiv j b\bmod l^n,\quad
0\le (a_j)_i<l^n,\qquad v_j=a_j/l^n\in D.
```

The $`v_j`$ are distinct with bounded real coordinates. Away from $`l`$ their coordinates are integral. At $`l`$, the vector $`v_j-l^{-n}j b`$ is integral and $`P_l b=0`$. Thus the finite hidden projections all lie in $`P(K^r)`$ in the chosen basis, a compact set. This proves the assertion.

Almost surely no two actual members of the process have the same $`p`$-coordinate, by the product pair law on a countable exhaustion and nonatomic local Haar measure. This holds simultaneously at all primes and in almost every component. Take a compact hidden set $`A`$ with $`\int_A f_I(y)\,dy=\eta>0`$ by (4), and let $`A'`$ be its sum with the fixed compact set just found. Use $`J`$ of the vectors above. Choose a compact open subgroup $`L\subset F`$ containing all their physical evaluations. Each actual member in $`I`$ with finite coordinate in $`L`$ and hidden position in $`A`$ yields $`J`$ lattice candidates in $`L\times A'`$, by adding the corresponding lattice vectors. All candidates so obtained are distinct. Indeed the shifts are distinct, and any collision between shifts of two actual members would imply equality in the $`p`$-coordinate by (8).

Taking expectations in the component extension, by (4) and the Haar translate of the covolume-one lattice we obtain

```math
J |L|\eta \le |L|\,|A'|.
```

The compact set $`A'`$ and $`\eta`$ are independent of $`J`$. This contradiction proves Lemma 2.
