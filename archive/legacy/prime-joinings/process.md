# Application to a recurring class

[Overview](README.md) · [Product version](products.md) · [Marked process](../prime-contact/README.md)

## 1. Input

Use [the marked class law with lattices retained](../prime-contact/lattice.md#1-the-data-in-a-real-component), with any fixed finite tuple of positive-weight classes. In particular we fix the color intensity measures and use the indicated invariant restrictions of positive probability. Use the law averaged over common finite translations as in [the joint construction](../prime-contact/lattice.md#2-a-joint-law-on-flags-and-samples). This preserves all the displacement data used here.

For one of these classes of direction dimension $`r`$, use its ordinary real lattice $`D=\Gamma`$ and its physical finite coordinate $`\lambda`$. Complete the marking $`\theta`$ by choosing the other finite coordinates $`\rho`$ as in [the direction construction](../prime-directions/data.md#2-real-and-finite-coordinates), independently of the sample given the lattice data including the extension. More precisely at a prime $`p`$ the lattice flag at powers of $`p`$ gives a unique transverse vector $`u_p`$ with $`\lambda_p(u_p)=1`$ such that the modules at $`p^j`$ have the form

```math
\ker\lambda_p+p^{-j}\mathbb Z_p u_p
```

using the integral kernel in the ordinary local lattice. Choose the determinant-one completion killing $`u_p`$ uniformly under the action on the last $`r-1`$ coordinates by $`SL_{r-1}(\mathbb Z_p)`$, independently at the different primes. These choices do not affect any of the flags.

The transformation for this marked lattice at any rational index $`t>0`$ is exactly $`T_t`$ of [the definition](README.md#1-lattice-data). This follows from [the action on the forms](../prime-directions/data.md#3-the-action), which preserves the uniform completion rule. Indeed the new ordinary subgroup before applying $`R_t`$ consists of the rational vectors with $`t\lambda(v)`$ and $`\rho(v)`$ integral. Its oriented basis change has determinant $`1/t`$. Thus the paired change on the physical form preserves determinant one. The same auxiliary forms kill the new transverse vectors in these coordinates and the compact groups on the auxiliary forms act equivariantly.
## 2. Pair conclusion

Count all ordered pairs per unit of real root time with positive real gap, including the colors and speeds of the two points in $`b`$. Divide the measure by the square of the total point rate. Under this measure the joint law of the displacement $`h`$ and the lattice $`L=(D,\theta)`$ is exactly of the form in [the theorem](README.md#3-the-joint-law), also retaining $`b`$.

Indeed [the pair transport](../prime-contact/lattice.md#3-change-of-scale-for-ordered-pairs) gives the marginal $`dh`$ and the change of scale (2), now extended by the completion rule in §1. Before weighting by pairs the real lattice and the entire flag sequence needed in the theorem have their Haar law by [the random line calculation](../prime-contact/lattice.md#4-the-random-lines). On a bounded gap window with root in $`[0,1)`$ the number of pairs has finite expectation, so the pair measure preserves every null set of these data. This proves all the hypotheses.

Consequently a single observed displacement can affect the lattice law through at most one direction with infinitely many common primes. If that direction exists, the invariant normalized row and the displacement specify the required primitive vector and marking. The rest of the conditional distribution is forced. The full marked lattice law **before** weighting is itself Haar by [the invariant marginal argument](products.md#2-an-invariant-marginal), since the rational shifts of the extension preserve the law.

The same reasoning applies to several chosen lattices whenever their joint real and flag data before weighting are absolutely continuous with respect to product Haar, giving [the product theorem](products.md#1-product-flags). That extra hypothesis requires separate verification in applications to several classes. Copying one lattice into two factors, for instance, would violate it. The conclusion here concerns all ordered pairs. Choosing a neighbor using additional information from the sample need not preserve the transport identity for the chosen pairs.
## 3. Simultaneous application

One can meet the extra hypothesis by selecting [one representative from each block of linked classes](../prime-blocks/flags.md#3-independence-between-the-representatives) on the invariant restrictions of that lemma. Indeed its product assertion gives the required real and flag data. The law on the representatives before weighting by pairs is therefore product Haar even with **all** finite markings, by the same invariant marginal argument. After weighting, at most one representative can contribute an aligned direction. Thus all other representatives have independent Haar laws even given the aligned lattice, the displacement and the speed and color marks.
