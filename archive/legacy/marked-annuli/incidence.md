# A limiting operator with the common centers removed

[Main results and proof index](README.md)

## 1. Columns and counts

Use the [hypotheses of the theorem](README.md#1-theorem) without approximation. Fix one layer and a bounded horizontal window of positive volume with null boundary. Use a bounded deterministic horizontal mark $`0\le r_N(j)\le1`$, recording the selection, with any desired restriction to positive labels included. The [rational incidence argument](../relative-allocation/application.md#1-an-incidence-with-rational-vertical-coordinates) gives in a joint limit the variables

```math
x=Bj,\qquad u=j\text{ at the finite primes},\qquad
z=N(v_N(j)t-n),\qquad l=n\text{ at the finite primes}.
```

Here $`n`$ can be rational, using an exhaustion by fixed denominators. Write $`r`$ for the limiting mark. The measure on the displayed variables in the incidence is

```math
dx\,du\,dz\,dl,\qquad
u\in\widehat{\mathbb Z}^{\,d},\quad l\in\mathbb A_f,
```

with additive Haar measure at the finite primes, of volume one on the integral part. We include the whole window, omitting the zero column in the zero layer. Put $`\bar r=\mathbb E[r\mid x,u,z,l]`$. By the [one-column law](../pair-incidence/README.md#3-an-arbitrary-joint-weight) this uses just $`x,u`$ and is also the conditional mean given the ordinary frame and the specified column. The same holds with fixed denominators by the indicated rational incidence. Use profinite limits $`s_*,h_*`$ of the integer coefficients of the layer, writing $`v=s_*u+h_*`$.

Take a countable family of sparse counts from [the affine covariance theorem](../slope-colors/affine.md#1-statement), including the original tests, sublist restrictions with their elections retained, variants specified below, and all affine copies with fixed positive rational dilation $`q`$ and rational shift $`b`$. Use an extraction for all of these, their common-center counts, the ordinary data, and the column marks. All the sparse lists used separately have energy $`o(N^3)`$ and size at most $`N`$. The variants use fixed numerator residue restrictions and the internal election of a containing sparse list. We always use the limiting count laws. Integrals against an unbounded number of columns are taken by exhaustion of ordinary charts **after** passing to limits, as in [the conditional Gram calculation](../relative-allocation/application.md#2-the-affine-conditional-gram-formula).

## 2. An abstract Hilbert space

To a base count $`X_i`$ with interval family $`I_w`$ and mask $`R_w`$ (including any residue restrictions) attach

```math
F_{i,N}(y,a)=\sum_w 1_{\{wy\in I_w\}}
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa)
  \quad\text{in }L^2(dy\,da/N),\qquad
(y,a)\in\mathbb R\times\mathbb A_f.
\tag{12}
```

Use $`F_{i,N}(q y,q a+b)`$ for the affine copy at $`qt+b`$. The simultaneous pullback is unitary by the product formula. For any two such copies the inner product is exactly the mean of their count at common centers for all sufficiently large $`N`$. To check this, first clear the dilation denominators by common unitary substitution. At integer dilations the finite integrand is invariant by translation by $`m\widehat{\mathbb Z}`$ for any common multiple $`m`$ of the residue moduli. Each allowed coset has volume $`1/m`$ and specifies one allowed rational center modulo $`m`$, by $`\mathbb A_f/(m\widehat{\mathbb Z})=\mathbb Q/(m\mathbb Z)`$. The real integral in (12), including $`1/N`$, gives the intersection length there. This also accounts for all shared centers between different labels and all rational shifts. The same period averaging works at the original time modulo $`N!`$ after clearing fixed denominators.

Let $`\mathcal V`$ be the Hilbert space obtained from the limiting Gram matrix on this family, quotienting by the zero space and completing. Each vector is represented initially by the sequence (12) or a fixed finite linear combination. For real tests other than interval indicators we use bounded approximation and then completion. In particular on the original list or any of the election lists below, with one common mask and any subset of labels, the squared norm for a test $`\phi(wy)`$ is at most

```math
\frac{\#\{\text{tested labels}\}}{N}
\|\phi\|_2^2.
\tag{13}
```

Indeed at most one speed is retained at each $`a`$, by the election and the same description of the finite cosets. For an individual label the real integral contributes $`1/w`$ times the squared norm, and the finite volume is at most $`w`$.

Affine pullbacks preserve the family and their inverses also act, so they act unitarily on $`\mathcal V`$. The shifts extend to all $`b\in\mathbb A_f`$. For each generating sequence the shifts contain a fixed open stabilizer $`m'\widehat{\mathbb Z}`$ valid at every $`N`$, by (12) and the fixed rational dilation. Approximation by rational shifts therefore suffices, and strong continuity follows by density. This construction only uses sequences with converging Gram matrices. It requires no realization of the full limit as radial functions on one fixed finite-adele space.

## 3. Removing the diagonal

For a generator $`f_i`$ denote the limiting centered count by $`B_i=X_i-m_i`$, with $`m_i`$ its mean. Let $`S_{ij}`$ denote the common-center part of $`X_i X_j`$, using the corresponding affine copies. Conditionally on $`\eta=(x,u,z,l)`$ on the marked incidence **before observing the mark**, we have

```math
\mathbb E[B_i\overline{B_j}\mid\eta]
  =\mathbb E[S_{ij}\mid\eta]=\langle f_i,f_j\rangle.
```

This follows from [the affine conditional moments](../slope-colors/affine.md#1-statement) given the ordinary data, and then restricting to the incidence, since the column is read on those data. The matrix $`S`$ is positive semidefinite almost surely. At finite size it is the Gram matrix of the hit records with coordinates indexed by centers. For any finite set of tests this passes to the joint limit.

Define for almost every $`\eta`$ the form

```math
\langle C_\eta f_i,f_j\rangle
  =\mathbb E\big[(r-\bar r)
(B_i\overline{B_j}-S_{ij})\mid\eta\big].
\tag{14}
```

It has norm at most two by the two conditional Gram identities and positivity, first on a countable rational complex span, then on $`\mathcal V`$. This subtraction permits arbitrary overlaps among different sparse elections without requiring an additional marked single identity for the shared tuples. Use the field $`C_\eta`$ on the Hilbert space

```math
\mathcal L=L^2(dx\,du\,dz\,dl;\mathcal V)
```

and write $`C`$ for the resulting operator. It commutes with multiplications in the base and with simultaneous pullbacks

```math
(y,a,z,l)\longmapsto(q y,q a+b,qz,ql+v b).
\tag{15}
```

Here the notation for $`y,a`$ means the action on the sequences defining $`\mathcal V`$. For rational $`q>0,b`$ use invariance of the incidence as in [the affine operator proof](../relative-allocation/application.md#3-the-covariance-operator). The mark, its conditional mean and the horizontal variables are preserved. The common-center terms transform by the same substitutions because equality of two centers is preserved. Strong continuity in both finite shifts extends this to $`b\in\mathbb A_f`$. In particular, at any prime with $`p^{e+1}\mid v`$ we may use the unitary coordinate change $`a'_p=p^e a_p`$ with multiplier $`p^{e/2}`$ on functions expressed in $`a'_p`$. The additive Haar measure of $`da_p`$ is $`p^e da'_p`$. Rewriting $`b'=p^e b`$ in shifts at that prime, the local coefficient becomes $`v/p^e\in p\mathbb Z_p`$. This gives the local projections of [Annuli §3](annuli.md#3-exact-prime-projections). For the contraction there divide $`C`$ by two.

## 4. A size bound in the original variables

Consider two base tests with sparse weights of modulus at most one, error windows enclosed in $`[-L_i,L_i]`$, and $`l`$ restricted to any subset of $`\widehat{\mathbb Z}`$. Write $`d_i`$ for the limiting mass per $`N`$ of their tested labels, including the probability of passing the numerator restrictions and winning. Then the pointwise absolute value of (14) is at most

```math
12 L_1 L_2 d_1 d_2.
\tag{16}
```

Indeed $`B_1\overline{B_2}-S_{12}`$ expands into the distinct-center count and three terms involving single means. The last constant term has zero expectation against $`r-\bar r`$. Ignoring the mark in absolute value leaves each other term bounded by the product of the two absolute majorant means, by the unmarked conditional moment formulas. Use the symmetric enclosing tests as majorants throughout. This also works for bounded weights varying continuously with the error, by step approximation, or for a countable family of such tests depending measurably on the base, by applying the same calculation in each fiber. In using a bound for a variable test one can always take the same enclosing tests uniformly.

Let $`D_c`$ be the simultaneous real dilation with action

```math
(D_c F)(y,a,z,l)=c F(cy,a,cz,l),\qquad c>0.
```

For the tests considered in this proof the real substitutions are obtained by (13) and simple approximation. If the two tests have $`|z|\le L`$, integrating (16) over the window and the indicated finite coordinates bounds their pairing by $`O(L L_1 L_2 d_1 d_2)`$. Applying $`D_c`$ to both divides this upper bound by $`c`$, since both error windows and the vertical window shrink by $`c`$ while the two amplitudes gain $`c^2`$.

We will show that (14) integrated on the base vanishes for the original tests with any bounded real windows in $`y,z`$ as specified below, and with the same finite factor $`1_{m\widehat{\mathbb Z}}(l)`$ on both sides. The [prime reduction](profiles.md) and [realization of the projected forms](realization.md) explain the inputs to the tensor argument.
