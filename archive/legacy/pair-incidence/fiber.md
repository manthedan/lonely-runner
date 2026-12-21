# The ordinary observation with two prescribed columns

[Main results and proof index](README.md)

Call a factor **primary** if it contains at least one of the [two chosen columns](README.md#2-conditional-independence). Treat the primary factors separately. In one of them let $`b=1`$ or $`2`$ be the number of chosen columns. We describe the conditional law of the unweighted incidence, using the [ordinary product Haar law](../progressions/bases.md#2-joint-haar-law).

## 1. Separating the layers

The layer indices form an $`r`$ by $`b`$ integral matrix of rank $`s`$. Put $`l=b-s`$ and $`n=D-l`$. In all the stated cases $`n\ge1`$. By Smith normal form make integral unimodular changes of the layer basis and of the tuple of columns so its layer matrix becomes $`l`$ zero columns followed by $`a_i e_i`$ for $`1\le i\le s`$, with $`a_i>0`$. Here the $`a_i`$ are fixed integers. We use these coordinates for the geometry of the tuple. We keep the original horizontal indices in testing the weights. Their tuple can be recovered from the new horizontal tuple alone.

Call the first $`s`$ offsets required, and the others free. The $`l`$ linear columns are independent in the linear lattice. The remaining columns have real positions, omitting the layer coordinate,

```math
y_i=M c_i+a_i W_i,\qquad c_i\in\mathbb Z^D, \tag{4}
```

where $`M`$ is a linear frame and $`W_i`$ an offset lift. These fixed changes of coordinates preserve, up to fixed factors, the condition that all positions are bounded with vertical coordinates of size $`O(1/p)`$.

## 2. Saturated type

An independent integral tuple of size $`l`$ has a unique presentation as a saturated basis times a fixed integral matrix $`R`$ from a countable list. A saturated basis is an ordered basis of the intersection of the span with the lattice. Choose one matrix $`R`$ of nonzero determinant in each left $`\mathrm{GL}_l(\mathbb Z)`$ orbit of such matrices. Starting from any basis of the intersection, the transition to the chosen convention is unique. Use the empty tuple of determinant one when $`l=0`$.

The original finite coordinates at all levels determine this **type** $`R`$. In fact the row lattice of the integral matrix of columns equals the row lattice of $`R`$, since a saturated basis has an integral left inverse. The row lattice is recovered by intersecting its finite completions with $`\mathbb Z^l`$, by Smith normal form. Multiplication by $`R^{-1}`$ recovers the original finite coordinates of the saturated basis. On each fixed type, residues of that basis are read at fixed, possibly enlarged, levels of the original tuple. The type is also locally constant in frame charts with specified integral column indices.

We apply this both to the linear tuple and, later, to the tuple of all $`b`$ extended columns. These give two types. When needed we partition by both. The type of the extended tuple requires no change of the actual layer basis used for (4).

## 3. The linear fiber

For a desired principal level $`m`$ take the auxiliary level $`m'=m\prod_i a_i`$, using the product over all primary factors. Prescribe the real positions in the tuple, its linear type and the original residues of its saturated linear basis at level $`m'`$. For (4) prescribe also its original linear and vertical coefficients modulo $`m a_i`$, equivalently $`c_i`$ modulo $`m a_i`$ in a frame at level $`m'`$. The choices of frame and offset lift at this level preserve these residues.

First consider the linear columns alone. Their unweighted incidence gives the invariant probability of the stabilizer of the real saturated basis, on the prescribed congruence fiber. More explicitly, take determinant-one frames carrying the first $`l`$ unit vectors to that basis. In these coordinates the fiber is the group

```math
\begin{pmatrix}I_l&X\\0&A\end{pmatrix},
  \qquad A\in\mathrm{SL}_n(\mathbb R),\quad
X\in\mathbb R^{l\times n}, \tag{5}
```

modulo its integral principal subgroup of level $`m'`$, with Haar probability. To see this, complete any saturated basis to a determinant-one integral frame, possible because $`n\ge1`$. Thus $`\mathrm{SL}_D(\mathbb Z)`$ acts transitively on these bases. The integral stabilizer of the first $`l`$ unit vectors surjects onto its reduction modulo $`m'`$ by lifting the special linear block and the $`l`$ rows. For $`n=1`$ the special linear block is trivial. Consequently the residues leave a single homogeneous fiber. Unfolding over the saturated bases gives the invariant law, as in the [one-column calculation](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). The quotient has finite volume since it is a torus bundle over a finite-volume special linear quotient. For each chosen local representative $`A`$, $`X`$ is uniform modulo $`m'\mathbb Z^{l\times n}`$. For $`l=0`$ we simply retain the full linear law.

## 4. Determining the required offsets

For each required offset take $`W_i`$ uniformly in a cell of $`m'M\mathbb Z^D`$. In summing (4) over $`c_i`$ in a specified residue class modulo $`m a_i`$, the resulting real intensity is

```math
(m a_i)^{-D}\,dy_i.
```

Indeed $`a_i W_i`$ is uniform in a parallelepiped of $`a_i m'M\mathbb Z^D`$, tiled by $`(m'/m)^D`$ cells of $`m a_i M\mathbb Z^D`$. This intensity is independent of the linear frame, so the linear law of §3 is unchanged. The required offset at level $`m`$ is now determined by (4) modulo $`mM\mathbb Z^D`$, since changing $`c_i`$ by $`m a_i`$ times an integral vector leaves the solution unchanged modulo that lattice.

Thus to integrate tests at level $`m`$ we can retain the higher linear level and indicated residues, then solve for the required offsets at level $`m`$. The extra choices in the higher lifts of these offsets are integrated out. Free offsets retain their independent uniform laws. Different primary factors use the product of these constructions, and all other factors retain their ordinary product law.
