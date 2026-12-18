# Independent columns and the first cuts

[Main results and proof index](README.md)

Use the notation of [the theorem](README.md#1-presentations-and-triple-counts). In this chapter all compact cutoffs take values in $`[0,1]`$. They are applied to the original lattice observations, independent of any changes of time in a calculation.

## 1. Ordinary intensity

Use the [ordinary product Haar law](../progressions/bases.md#2-joint-haar-law). Write $`D=d+1`$ in a factor. The unweighted limiting intensity of independent triples in their real positions $`(Bj,N(vt-n))`$ is product Lebesgue measure. To check this it suffices to work factor by factor.

As in [the separation of layers](../pair-incidence/fiber.md#1-separating-the-layers), take Smith normal form of the layer matrix by fixed integral unimodular changes on the columns and layers. We have $`l=b-s`$ linear columns and $`s`$ columns using different offsets, with each offset multiplied by a positive integer. These changes preserve the full count of tuples when the test is transported along with them. They preserve Lebesgue measure on all the positions together. Independence reduces to that of the $`l`$ linear columns. Given the linear lattice, integrating the $`s`$ uniform offsets and summing the corresponding lattice points gives $`s`$ independent Lebesgue intensities by translation on the torus.

For the linear columns, $`l<D`$ by (1). Use Siegel's formula for the first nonzero column. If one or two independent columns have already been prescribed, condition also on their saturation type as in [the linear fiber law](../pair-incidence/fiber.md#3-the-linear-fiber). The [additional column calculation](../pair-incidence/plane.md#3-the-third-column) gives ordinary Lebesgue intensity for the next column independent of them. Indeed if the saturated parallel lattice has volume $`\Delta`$, the projected lattice in the orthogonal complement has volume $`1/\Delta`$ and dimension at least two. Its nonzero vectors have intensity $`\Delta`$, and each has uniform lift modulo the parallel lattice, contributing the inverse factor. This proves the assertion.

On a compact cutoff, all available columns in bounded positions and fixed layers have bounded local coordinates on finitely many charts. In particular there is a fixed cap on the **total** number of raw hits, before any masking. Independence is determined by the integral coordinates. The ordinary intensity gives zero mass to window boundaries. Consequently taking the limit and then exhausting the cutoffs computes the stated Lebesgue intensity. It gives the same answer as counting with no cuts in the limiting law. With bounded weights, the same procedure applies in any further joint limit retaining the hits, by domination by this unweighted limiting incidence. For arbitrary varying tests one can always extract such limits in local charts by adjoining bounded marks to the countable column choices. We record the hit decisions themselves if the tests are discontinuous.

Two deletions will be used on every fixed compact cutoff.

* We may ignore any equal centers $`n_i/v_i=n_j/v_j`$ among independent triples. Normalize the two affine speed forms by a common maximum of the norms of their linear parts and absolute constant terms. Along an extraction let their limits at the respective horizontal positions be $`\lambda_i,\lambda_j`$, at least one a nonzero affine form. With $`z_i=N(v_it-n_i)`$, equality would force $`\lambda_i z_j=\lambda_j z_i`$ in the limit, a null set by product intensity. One may bound the incidence first by closed neighborhoods shrinking to this set. Equal centers modulo one coincide in a common real lift for large $`N`$.
* We may now ignore $`o(N^2)`$ exceptional pairs in any two positions. Distinct centers hit in the common centered window $`[-R,R]`$ with probability at most $`4R^2/N^2`$ per ordered pair, by [the pair estimate](../pair-incidence/positions.md#1-uniform-integrability), and all completions have bounded total count. Also $`o(N)`$ single labels in a position cost $`o(1)`$ by first moments. Such pair and label restrictions likewise cost $`o(1)`$ in every bounded nominal sum normalized by $`N^3`$.

## 2. Layers and high pairs

Suppose in each layer in use there are two labels in bounded positions of height at least $`N^{\widehat b-o(1)}`$ as a pair. This follows in particular from the hypothesis of [the corollary](README.md#2-winners) on every layer contributing a positive limiting fraction. We verify (2) for all full windows on these layers, even when different factors are involved.

For each layer put

```math
g_k=\gcd((aB)_1,\ldots,(aB)_d,h^Tk),\qquad
A_k=\max(\|a\|,|h^Tk|).
```

Every label there is a multiple of $`g_k`$ and is $`O(A_k)`$ in bounded positions. Thus $`A_k/g_k\ge N^{\widehat b-o(1)}`$. Off $`o(N)`$ labels we have $`|v|\ge A_k N^{-o(1)}`$, by the shrinking mesh and the null zero set of any limit of the normalized affine form. Here and below the subpower cutoffs may be chosen by diagonalization.

For any nonzero integer $`m`$ of polynomial size,

```math
\frac1N\sum_j\log\gcd(v/g_k,m)=o(\log N)
\tag{5}
```

uniformly. For each $`p^e\mid m`$, divisibility of $`v/g_k`$ by $`p^e`$ is impossible if all linear coefficients after division are multiples of $`p`$, since then the constant is a unit. Otherwise vary one coordinate having a unit coefficient. In an enclosing ball the number of indices satisfying the divisibility test is

```math
O\big(N/p^e+N\max_i\|B_i\|\big)
```

with $`B_i`$ the basis columns. Indeed along a line in direction $`B_i`$ one residue class is possible. The projected lattice orthogonal to that column has covolume $`1/(N\|B_i\|)`$ and a shrinking basis, by projection of the other columns. It gives $`O(N\|B_i\|)`$ lines meeting the ball. This includes $`d=1`$ with just one line.
 Sum the bound with weight $`\log p`$. The part from $`1/p^e`$ costs $`o(\log N)`$ after normalization, by splitting at a large fixed prime power size and using $`\sum_{p^e\mid m}\log p=\log|m|`$. This proves (5).

For a label $`w`$ in any other position,

```math
H(v,w)\ge\frac{|v|}{g_k\gcd(v/g_k,w)}.
```

Apply (5) with $`m=w`$ and use Markov's inequality to prove the required assertion.

## 3. The two early cuts

Fix a small $`\epsilon>0`$. Use the disjoint [fast and unequal-gcd cuts](../level-pairs/cuts.md#1-setup-and-a-nonnegative-sieve). First remove products of dyadic absolute speed bands with one speed faster than the other two by a factor at least $`N^\epsilon`$, comparing the lower endpoint with both upper endpoints. Then remove triples with a pair gcd at least $`N^\epsilon`$ times the triple gcd. Write $`\mathcal D`$ for their union. The remaining triples have

```math
\frac{D_*}{H(v_i,v_j)}\ll N^{2\epsilon},\qquad
D_*=\frac{\max_i|v_i|}{G},\qquad
G=\gcd(v_1,v_2,v_3). \tag{6}
```

On a compact cutoff the contribution of independent triples in $`\mathcal D`$ with the three tests of (3) is at most

```math
\frac1{N^3}\sum_{(j_1,j_2,j_3)\in\mathcal D}
\prod_i|I_{j_i}|\frac{|C_{j_i}|}{q}+o(1). \tag{7}
```

Here and below we can take $`\epsilon`$ tending to zero sufficiently slowly by diagonalization. Only countably many fixed cutoffs and tests are needed at a time.

For clarity we verify the residue extension of the cited proof. Remove the exceptions from §1, including (2) failures. Split each list by sign, changing both numerator and error signs where necessary, and sum over fixed residues $`r_i\bmod q`$, using only labels on which each residue is allowed. Empty or repeated labels cost nothing, since any two hits of the same positive speed have the same center. The labels remaining in each list are positive and distinct. For each allowed triple the score is at most one. Whenever it is positive, the total number of hits in the common centered window at original time is bounded by a fixed $`B`$.

Take $`t=q\tau`$ and average over integral translates of $`\tau`$ to get a periodic score. The single tests are now ordinary interval tests at time $`\tau`$ of the form

```math
v\tau-m\in -r_i/q+ I_j/(qN),\qquad m\in\mathbb Z,
```

with the indicated signs already accounted for. The number of these translated hits is bounded by $`B`$ whenever the periodic score is positive. The shifts are bounded but need not be small. In (2) of the cited proof the variation estimate on the translated overlap uses only interval lengths, hence gives the product of means with error $`O_R(1/(NH))`$ unchanged. Each mean is now $`|I_j|/(qN)`$. No winner masks or numerator sieves are needed.

In [the fast case](../level-pairs/cuts.md#2-one-fast-label) the translated endpoints have the same neighborhood cost. Convolution with the averaging triangle uses only the integral of the translated overlap. The cap at cells containing both slower hits remains valid. In [the unequal-gcd case](../level-pairs/cuts.md#3-different-pair-gcds) the test for a multiple of $`g`$ is still visible under $`g\tau\bmod1`$, so the projected count cap is valid. The conditional overlap error again uses only variation, unchanged by translations. The cost of infrequent pairs uses §1 at the original time. The partition by earlier gcd tests and all counts of divisors are unchanged. Thus the proof of (1) there gives (7) on summing the finitely many residue and sign choices.
