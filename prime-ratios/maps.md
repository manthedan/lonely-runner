# Rational maps between two drift directions

[Results](README.md) · [Direction notation](counts.md#1-directions-and-notation)

We prove that a nonzero rational linear map $`M\colon U_C\to U_D`$ satisfying

```math
M u_C=d u_D \tag{10}
```

for some real $`d`$ between the drift vectors of two positive real classes is necessarily physical multiplication by $`d`$. It is an isomorphism, and all choices differ only by rational factors. In particular a self-map in (10) is a rational scalar. Here $`M`$ applied to a real vector denotes the real extension. The assertion holds almost surely for every pair of positive classes, without coverage.

Use the [marking conventions](counts.md#1-directions-and-notation) with positive rate thresholds. Also mark one occupied coset of each class's rational direction space above a positive rate threshold, with just one class and coset if $`C=D`$. These choices are transported bijectively by every projection by [the coset theorem](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). All arguments apply after conditioning on ranks and the selected speed intensities, with constant speed if speed marks are absent. The ranks are at least two by [the dimension bound](../tight-erosion/windows.md#2-dimension-one-is-impossible).

For each marked coset use the hidden coordinates and the compact sets [from its Fourier transform](../tight-erosion/windows.md#1-local-shapes). We write $`K_{C,\infty}`$ for the compact symmetric convex body in $`(U_C)_{\mathbb R}/\mathbb R u_C`$ and $`K_{C,p}`$ for the compact open module in $`U_C\otimes\mathbb Q_p`$, using the chosen coset of $`C`$. They are independent of translations of the hidden locations. They transform by the linear part under invertible affine changes of coordinates. In a rational basis $`K_{C,p}=\mathbb Z_p^{r_C}`$ at all sufficiently large primes in each environment.

## 1. The only self-maps

Set

```math
A_C=\{\ell(u_C):\ell\in U_C^*\}\subset\mathbb R
```

using the rational dual. This is the rational span of the coordinates of $`u_C`$, of dimension $`r_C`$ by their rational independence. Evaluation at $`u_C`$ identifies the dual with $`A_C`$. Thus a self-map in (10) corresponds to multiplication by $`d`$ on $`A_C`$ via transposition. The set of possible $`d`$ is a finite extension of $`\mathbb Q`$, since it is a subalgebra of $`\mathbb R`$ contained in $`a^{-1}A_C`$ for fixed nonzero $`a\in A_C`$. In particular we need exclude only countably many possibilities.

Suppose a fixed irrational algebraic integer $`d`$ occurs with positive probability, clearing a fixed denominator if necessary. Restrict to this event, which is preserved by all projections since the drift is unchanged. Write $`f\in\mathbb Z[X]`$ for its monic irreducible polynomial. We have $`f(M)=0`$ for the unique self-map $`M`$ by the dual description.

There is a set of primes with divergent sum of reciprocals for which $`f`$ has no root modulo $`p`$. Indeed its Galois group is transitive on the roots, so the average number of fixed roots of a group element is one by counting stabilizers. The identity fixes at least two, hence some element fixes none. Apply the [Frobenius density theorem as stated by Stevenhagen and Lenstra, p. 32](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf#page=7) to its cycle type. Positive Dirichlet density suffices.

At each prime $`p`$ choose a uniform projection residue $`j`$ and write $`K'_{C,p}`$ for the new compact module, using the common rational coordinates. By stationarity of the marked law,

```math
\Pr\{M K'_{C,p}=K'_{C,p}\}\to1. \tag{11}
```

Indeed $`M K_{C,p}=K_{C,p}`$ eventually in every original environment, since $`M`$ is an invertible rational matrix. The event is intrinsic under basis changes and uses the same $`M`$ after projection.

Along a subsequence of the indicated rootless primes we also have with probability tending to one

```math
K'_{C,p}=p^{-1}\{v\in\mathbb Z_p^{r_C}:L_p(v\bmod p)=0\} \tag{12}
```

for some nonzero linear form $`L_p`$ over $`\mathbb F_p`$. To verify this use [the first digit theorem](../prime-channels/README.md#1-result) for the selected coset. Its random exceptional prime set has finite reciprocal sum almost surely. Hence one can choose the subsequence so the probability of an exception tends to zero. Indeed average the exceptional indicators with weights $`1/p`$ over successive prefixes of the indicated primes and use bounded convergence.

At a typical point in the coset the joint law of its hidden $`p`$ coordinate and its finite mark mod $`p`$, in the given environment, is then close in mean total variation to a Haar integral vector and a permutation of a nonzero linear form on its reduction. This follows from the almost sure finite errors in that theorem by bounded convergence, and from convergence of the hidden marginal to integral Haar in total variation by absolute continuity on the adèles. Both laws have uniform second marginal, so also after conditioning on the uniform residue $`j`$ the mean total variation tends to zero. At distance less than $`1/4`$ the compact module from the Fourier threshold $`1/2`$ is exactly the direction module of the approximating coset. Indeed the latter law has Fourier modulus one on the annihilator and zero elsewhere, and every complex coefficient changes by less than $`1/2`$. The subsequent coordinate change is division by $`p`$ up to translation. This proves (12).

With probability tending to one $`M`$ is also integral and invertible at $`p`$ in the source coordinates. Then (11) and (12) force a left eigenline for $`M\bmod p`$. The eigenvalue is a root of $`f\bmod p`$, a contradiction. This proves that all self-maps are rational scalars.

## 2. A real norm that contracts under projection

Let $`\mathcal V`$ be the rational space of maps $`M`$ satisfying (10). The scalar $`d=d_M`$ is unique and depends linearly on $`M`$. If $`d_M=0`$ for a rational map then $`M=0`$, by the rational independence of the source coordinates. Extend both $`M`$ and $`d_M`$ to $`\mathcal V_{\mathbb R}`$. Write $`\bar M`$ for the induced map on the real quotients by the two drift lines. Define a seminorm and a linear map on $`\mathcal V_{\mathbb R}`$ by

```math
N(M)=|d_M|+\|\bar M\|_{K_{C,\infty}\to K_{D,\infty}},
  \qquad S(M)=L_D M-d_M L_C.
```

The norm of a map uses the gauges of the two bodies. The real form $`S(M)`$ vanishes on the source drift, so is a form on the source quotient. Let $`\mathcal E=\ker N`$.

We claim

```math
S(\mathcal V_{\mathbb R})=S(\mathcal E). \tag{13}
```

Take the norm of the induced linear map from $`\mathcal V_{\mathbb R}/\mathcal E`$ with norm $`N`$ to the space of quotient forms modulo $`S(\mathcal E)`$ with the quotient of the dual norm from $`K_{C,\infty}`$. Call this number $`Z`$, taking zero on a zero-dimensional domain. It is finite and measurable by finite-dimensional linear algebra, for instance by choosing a basis from a countable enumeration of rational matrices and using dense tests in each resulting real span.

At all sufficiently large $`p`$ in a given environment, both real hidden bodies are divided by $`p`$ exactly on projection to **any** residue mod $`p`$. By [finite-dimensional visibility](../prime-rank/README.md#1-the-theorem), the real hidden observation of each coset is independent of the residue for all but finitely many $`p`$. The hidden coordinate change is division by $`p`$ up to translation in the common physical rational spaces. All the spaces, drifts and physical evaluation maps are unchanged. Thus $`N`$ is unchanged but the dual norm of a form and its quotient norm are divided by $`p`$. The new value of $`Z`$ is $`Z/p`$. Since the new law of $`Z`$ equals the original law for each $`p`$, letting $`p\to\infty`$ gives $`Z=0`$ almost surely. This proves (13).

## 3. The kernel of the seminorm

We show $`\mathcal E=0`$. Use $`A=A_C`$, and choose $`b_0\ne0`$ in $`A_D`$. Put $`B=A_D/b_0`$, so $`1\in B`$. Identify the rational dual spaces with $`A,B`$ by evaluation at $`u_C,u_D/b_0`$ respectively. Write $`e_A,e_B`$ for the real extensions of the inclusions into $`\mathbb R`$. The transpose of $`M`$ corresponds to multiplication from $`B`$ to $`A`$ by

```math
t=b_0d_M\in X=\{z\in\mathbb R:z B\subseteq A\}.
```

Conversely each $`t\in X`$ gives such a map. In particular $`X\subseteq A`$. Use the real bilinear extension $`X_{\mathbb R}\times B_{\mathbb R}\to A_{\mathbb R}`$ of this multiplication. These are formal tensor spaces, and $`e_A`$ of a product equals the product of the evaluations.

Under these identifications let $`l_A,l_B`$ represent $`L_C,b_0 L_D`$. Both have evaluation one. The space $`\mathcal E`$ consists exactly of the $`t\in X_{\mathbb R}`$ satisfying

```math
e_A(t)=0,\qquad t b=e_B(b)t\quad(b\in B). \tag{14}
```

Indeed $`\bar M=0`$ with $`d_M=0`$ means the image lies in the target drift line, so the transpose kills $`\ker e_B`$, and $`t 1=t`$. Also $`b_0 S(M)`$ corresponds to $`t l_B-e_A(t)l_A`$. For $`t\in\mathcal E`$ this is $`t`$ itself. Therefore (13) says

```math
t l_B-e_A(t)l_A\in\mathcal E
  \qquad(t\in X_{\mathbb R}). \tag{15}
```

Suppose $`\mathcal E`$ contains a nonzero $`t`$. Take the smallest rational subspace $`U\subset X`$ supporting this vector. For every $`b\in B\setminus\{0\}`$, multiplication by $`b`$ is rational and injective from $`X`$ to $`A`$. Hence the smallest supporting space of $`t b`$ in $`A`$ is $`b U`$. By (14) this is $`U`$. It follows that the field $`F`$ generated over $`\mathbb Q`$ by $`B`$ is finite-dimensional and $`U`$ is an $`F`$-space. Indeed the scalars preserving $`U`$ form a finite field extension by the argument of §1.

Choose $`v\ne0`$ in $`U`$ and $`b\in B`$. Apply (15) to $`v b`$ and $`v`$, subtracting $`e_B(b)`$ times the latter identity. This gives

```math
v (b-e_B(b))l_B\in\mathcal E,
```

where $`b`$ acts by multiplication on $`F_{\mathbb R}`$ and $`e_B(b)`$ acts by the real scalar. The displayed vector lies in $`(vF)_{\mathbb R}\subseteq U_{\mathbb R}`$. Applying (14) to it and using injectivity of multiplication by $`v`$ gives

```math
(b-e_B(b))^2 l_B=0
  \quad\text{in }F_{\mathbb R}.
```

But multiplication by $`b`$ is diagonalizable over $`\mathbb C`$ since its minimal polynomial is separable. Thus $`b l_B=e_B(b)l_B`$ for every $`b\in B`$. The smallest rational supporting space of $`l_B`$ is a nonzero subspace of $`B`$ preserved by all these multiplications. It is an $`F`$-subspace of $`F`$ itself, hence the whole field. Consequently $`B=F`$. This contradicts §1 for class $`D`$, since $`A_D=b_0 F`$ and $`\dim B=r_D\ge2`$.

This proves $`\mathcal E=0`$, hence $`S=0`$ by (13). A rational map satisfying (10) therefore acts on physical real numbers by multiplication by $`d_M`$. For a nonzero map this implies $`r_C\le r_D`$, while the injection $`d_M A_D\subseteq A_C`$ gives $`r_D\le r_C`$. The map is an isomorphism. Comparing any two by composition with the inverse gives a rational scalar by §1. Exhaustion of the marking thresholds proves all assertions.
