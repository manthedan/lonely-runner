# Uniform exponential estimates

[Projections](blocks.md) · [Separation](angles.md)

## 1. Compression with few positive indices

Here is the elementary tensor inequality we use. At each prime of
$`G\cup B`$ let $`A_p`$ be a positive operator on the input space of
[the local factors](blocks.md#2-the-allowed-local-factors), with

```math
\|A_p\|\le C_0,\qquad
a_p=\langle A_p h_0,h_0\rangle\in[1/2,2],\qquad
\|(A_p-1)h_0\|\le C_0/\sqrt p \tag{11}
```

for a fixed absolute constant $`C_0`$. For any $`f`$ in the subspace
spanned by tensors with at most $`\eta L`$ positive indices,

```math
\left\langle \bigotimes A_p f, f\right\rangle
  \le e^{\epsilon_\eta L}\prod_p a_p\ \|f\|^2,\qquad
\epsilon_\eta=O_{C_0}(\eta\log(2/\eta)), \tag{12}
```

for $`\eta`$ sufficiently small. Arbitrary outside multiplicity is
permitted, as are measurable parameters with uniform bounds, in
which case use (12) pointwise.

Indeed let $`D`$ be identity on $`h_0`$ and multiplication by $`\sqrt\eta`$
on its orthogonal complement at each prime. Then
$`\|D A_p D\|\le a_p+O_{C_0}(\eta/p)`$. The off-diagonal block has
norm at most $`C_0\sqrt{\eta/p}`$ and the other diagonal block has norm
at most $`C_0\eta<1/4`$, so this follows from the two-by-two eigenvalue
formula. The norm of $`(\bigotimes D)^{-1}`$ on the indicated subspace
is at most $`\eta^{-\eta L/2}`$. Multiplying the bounds proves (12)
since $`H_g+H_b\le L+O(1)`$.

## 2. Good and bad contributions

Use the real frequency and operators of
[the block construction](blocks.md#3-a-two-dimensional-space-at-each-active-bad-prime).
For any set $`V`$ of primes put
$`C_V(s)=\sum_{p\in V}p^{-1}\cos(s\log p)`$. For $`c\in\mathbb R`$ use
the bounded self-adjoint operator

```math
S(c)=2\sum_{p\in G}p^{-1/2}
\operatorname{Re}(e^{ic\log p} U_p). \tag{13}
```

Here $`\operatorname{Re} A=(A+A^*)/2`$. For $`|t|\le1`$ the local
factors of $`\exp(t S(c))`$ at fixed $`\tau`$ are the exponentials with
$`U_p`$ replaced by $`e^{-i\tau\log p}Z_p`$. They satisfy (11) after
compression to the allowed input factors. In fact each exponent has
norm $`\le2/\sqrt p`$. The moments of $`Z_p`$ at $`h_0`$ are
$`p^{-|k|/2}`$ for powers $`k\in\mathbb Z`$ by direct scaling of the
ball. Therefore

```math
\log a_p=
  \frac{t^2+2t\cos((\tau-c)\log p)}p+O(p^{-3/2}). \tag{14}
```

Use the linear and quadratic terms of the exponential for this
formula.

At the bad primes take a nonnegative weight $`u_p\le 5`$ when active
and one otherwise. The compression of this multiplier by the
isometry $`V_{p,\tau}`$ satisfies (11) since the active part on $`h_0`$
has norm $`O(p^{-1/2})`$. By the estimates following (10),

```math
\log a_p=2(u_p-1)/p+O(p^{-2}). \tag{15}
```

We also use the weight $`e`$ on the active coordinate orthogonal to
$`b_p(\tau)`$, and one everywhere else. Its compression satisfies
(11) with $`\log a_p=O(p^{-2})`$, since the norm in that coordinate
is $`O(1/p)`$ on $`h_0`$.

On the summand for an active set $`T`$, denote by $`K(\tau)`$ the
operator counting the factors orthogonal to $`b_p(\tau)`$, $`p\in T`$.
It is the sum of commuting coordinate projections. The preceding
special weight gives exactly the operator $`e^{K(\tau)}`$.

For $`F`$ equal to $`F_L`$ or $`F_R`$ the estimates just proved give

```math
\begin{split}
  \left\langle e^{t S(c)}\prod_{p\in T}u_p\, F,F\right\rangle
&\le
  \exp\left(\epsilon_\eta L+t^2 H_g+
  \sup_{\tau}2t C_G(\tau-c)
  +\sum_{p\in B}\frac{2(u_p-1)}p+O(1)\right)\|F\|^2,\\
\langle e^{K(\tau)} F,F\rangle
&\le\exp(\epsilon_\eta L+O(1))\|F\|^2.
\end{split} \tag{16}
```

Products involving $`T`$ act on each summand separately. In the first
line take the supremum on the band in use. We may restrict the vector
to any measurable subset of its band and take the supremum there.
For use with weights depending on $`\tau`$, we may put the sum over
$`B`$ inside the same supremum as the cosine term. These assertions
follow by applying (12) on the preimage of $`F`$ under the isometry
and using [the passage of quadratic inequalities](blocks.md#4-passage-of-quadratic-inequalities).

## 3. Restrictions on each side

Fix $`0<\delta<1/100`$ sufficiently small in terms of $`\nu`$. We will
take $`\eta`$ so small that $`\epsilon_\eta\le\delta^2/1000`$. Use only
the summands with

```math
\big||T|-2H_b\big|\le\delta L. \tag{17}
```

In particular $`|T|\le3L`$ for large $`L`$. Apply in each such summand
the projection

```math
P_T(\tau)=1_{\{K(\tau)\le\delta L\}}.
```

The squared norm lost on either vector is at most
$`O(\exp(-c_0\delta^2 L))`$ times its original squared norm, with
$`c_0>0`$ absolute. For (17), use the first line of (16) with $`t=0`$
and $`u_p=e^{\pm\delta/16}`$, followed by the exponential Markov bound.
Use $`e^v-1-v\le v^2`$ for $`|v|\le1`$ and $`H_b\le L+O(1)`$.
For the second restriction apply the second line directly.

Divide $`I_R`$ into equal intervals of lengths between $`r/2`$ and $`r`$,
with

```math
r=(L^2\log x)^{-1}.
```

We may suppose the band has positive length. Use $`c_j`$ for their
centers and $`F_j`$ for the restriction of the original $`F_R`$ to
interval $`j`$. On $`F_j`$ apply in addition the projection

```math
D_j=1_{\{S(c_j)\ge2H_g-\delta L\}}. \tag{18}
```

The same squared norm estimate applies relative to $`\|F_j\|^2`$.
Indeed $`C_G(\tau-c_j)\ge H_g-O(1)`$ on the interval, and (16)
applies with $`t=-\delta/16`$ and $`u_p=1`$. All these restrictions
commute, and the interval pieces remain orthogonal before applying
$`C`$.

Finally replace $`P_T(\tau)`$ on the right interval by $`P_T(c_j)`$.
This has operator norm cost $`O(1/L)`$ on (17). Conjugate by the tensor
product of the diagonal rotations carrying $`b_p(\tau)`$ to $`b_p(c_j)`$.
The distance of this tensor product from the identity is at most
$`\sum_{p\in T}r\log p\le3/L`$. The same bound up to doubling holds
for the change of projection. These costs suffice by contraction,
since the right vector is assembled from orthogonal interval pieces.

The projections (17), (18) and $`P_T(c_j)`$ commute with $`C`$ on the
direct sum. In particular we can transfer all right restrictions
except the interval itself to the left side of the pairing.
