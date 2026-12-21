# Returning to the elected tests

[Theorem](README.md) · [Sparse blocks](blocks.md) · [Interchange](swap.md) · [Kernel](kernel.md)

## 1. Conjugation

Work first on $`\mathcal V^+`$ over the vertical variables $`(z,l)`$.
Set the operator to zero on $`z<0`$. On $`z>0`$ use the unitary
change from $`dz\,dl`$ to $`ds\,dl`$ given in the original variables by

```math
G(s,l;y,a)=e^s F(e^s,l;e^s y,a+l). \tag{21}
```

The factor is the square root of the Jacobian from the variables
$`z`$ and the real sparse coordinate together. For the Gram spaces
this uses the measurable families of translations and normalized
real dilations from [the block construction](blocks.md#3-dilations-and-projection).
Under (21) the pullback in (2) becomes

```math
G(s,l;y,a)\longmapsto
q^{-1}G(s+\log q,ql+b;y,qa).
```

The factor $`q^{-1}`$ splits into $`q^{-1/2}`$ for $`l`$ and
$`q^{-1/2}`$ for the sparse finite dilation. The latter combined
with the shift in $`s`$ acts on the radial subspace for $`q=p`$
by (10) with passive variable $`\eta`$.

On the radial subspace take $`A`$ of (16) in $`s,\rho,k`$, the
rank-one orthogonal projection onto $`1_{[1,2]}(\eta)`$ in the
$`\eta`$ variable, and the identity in $`l`$. Extend by zero on
the orthogonal complement. This self-adjoint contraction
commutes with the transformed pullbacks because the radial
subspace is reducing for the finite dilations, (10) holds
at every prime, and products and inverses give every positive
rational. It also commutes with the transformed base multipliers
by (16). Undo (21) and compress to $`\mathcal V`$ over the base.
This retains all the commutations, since $`\mathcal V`$ is
preserved by (2) and its inverses.

## 2. Size

In measure $`d\Lambda`$ of (6) the operator on radial fibers
has kernel bounded by $`C(P_0)e^s/c_0`$ in absolute value.
Indeed the kernel of the projection in $`\eta`$ is bounded by
one and (20) uses measure without $`c_0`$.

The fiber unitary in (21) takes $`f`$ to
$`e^{s/2}f(e^s y,a+l)`$, with the other $`e^{s/2}`$ accounting for
the base measure. Its radial projection has $`L^1(d\Lambda)`$
norm at most $`e^{-s/2}\|f\|_{\mathrm{mass}}`$ by (8).
The factors from two inputs therefore cancel $`e^s`$ in the
kernel bound. Multiply the compressed operator by
$`\min(1,c_0/C(P_0))`$ to obtain $`C`$ satisfying (3).


## 3. Nonzero pairing

Take $`F`$ as in (4). For $`l\in K`$ the finite translation by $`l`$
in (21) preserves the original elected count. Thus by (9) the
radial projection of (21), further projected in $`\eta`$, is

```math
e^s 1_{[0,1]}(s)1_K(l)1_{[1,2]}(\eta)
1_{\{\rho\le\log 2\}}\,\mathbf1(k).
```

Indeed for $`\rho\le\log 2`$ the factor
$`e^\rho(\lfloor e^{-\rho}\rfloor+1)`$ is at most two, and
$`e^s\eta`$ in the indicated ranges is at most $`2e`$.

Passing to $`h`$ as in (16), the nontrivial part is

```math
e^{s-v}1_{[0,1]}(s)1_{\{v\ge-\log 2\}}\,\mathbf1(k).
```

Temporarily omit the adjustment to (12) at every prime.
This leaves $`\mathbf1`$ fixed exactly, so (16) on this input
uses just the scalar kernel $`\psi(s-v-v')`$ in measure $`dv'`$
at $`s`$, as in (19) with scalar multiplier one in place of the
prime product. The pairing before the final positive scaling is

```math
c_0\int_{0}^{1}\int_{v,v'\ge-\log 2}
e^{2s-v-v'}\psi(s-v-v')\,dv\,dv'\,ds>0.
```

For instance the integrand is positive on
$`1/2\le s\le3/4,\ 0\le v,v'\le1/8`$.
By (15) and Plancherel the adjustment changes this pairing by
$`o(1)`$ as $`P_0\to\infty`$. Choose $`P_0`$ large enough to retain
strict positivity. Compression to $`\mathcal V`$ preserves this
pairing and the final scalar is positive. This proves (4).
