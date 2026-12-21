# Ordering and exact atoms

[Results](README.md) · [Local predictions](rules.md)

We use the hypotheses and notation of [§1](README.md#1-the-three-recurrence-tests). Component assertions hold up to null sets and transformation assertions almost surely for each fixed transformation. All rational dilations can be considered simultaneously.

## 1. The selections

In the ordinary cell, projecting onto finite residue $`j\bmod d`$ means keeping the indicated points and sending

```math
(s,z)\longmapsto (s/d,(z-j)/d).
```

This preserves the law by the symmetries on $`G`$. Use the [consistent ordering on the full space](../prime-weyl/phases.md#2-ordering-on-the-full-extension) for the real cosets and the [finite ordering](../finite-blocks/components.md#1-rates-and-ordering) for the finite cosets. Each orders by decreasing positive rate with ties broken uniformly, carrying the marks under every symmetry. Use independent random choices for the tie breaks. The two orderings give equivariant selections. In particular the real cosets have consistent identifications across ordinary and enlarged cells, since the earlier cells in the exhaustion are residue projections of later ones after rescaling. The real construction applies to all points in $`Y_R`$ by [real recurrence](../prime-lags/README.md#1-setting).

We use the real and finite component results after adjoining the two orderings. An ergodic component projects to an ergodic component of any factor. In applying earlier results stated for a marked coset, one can impose a positive rate threshold and use domination by the law summed over eligible choices as in the cited orderings. In particular the real conclusions can be used within real components of the entire ordered process even when computed from the ordinary cell alone. The finite conclusions use the corresponding finite components.

Fix any indices, treating absent cosets as empty sets. The point processes $`R,C,A=R\cap C`$ all have the following properties, by equivariance and [the component rate formula](../finite-blocks/components.md#1-rates-and-ordering). Each has an intensity in the finite component of the form $`w\,ds\,dz`$ with $`w`$ invariant under all translations and positive rational dilations. Conditional on its rate, each process has the same symmetries with product factorial pairs at that rate. In real components its point intensity is again $`w\,ds\,dz`$. Indeed normalized counts on $`[0,T)\times B`$ for a fixed compact open $`B\subset F`$ converge to $`w|B|`$ in mean square after division by $`T`$, by that product formula. The real mean ergodic theorem identifies this limit with the component rate. Use countably many tests.

Thus these rates are positive whenever the corresponding process is nonempty, almost surely. A positive rate gives infinitely many points in the ordinary cell by the real ergodic theorem. We may condition on the rate of a selected process and use the [single-prime frequency comparison](../prime-lags/single.md#2-absolute-error) for that process in its own right. The decomposition for the ordered law gives the same component frequencies for the selection since the selection is a factor and the rate invariant. The same observations apply to the [exact displacement results](../prime-atoms/transfer.md#1-exact-transfer-of-every-atom). In particular every result for a component which only uses the selected process applies to its image in almost every such component.

## 2. A table fixed by all translations

In a real component take the exact displacement measure in the ordinary cell, per unit root time divided by the rate. Its atomic part is a countable weighted table of pairs $`(h,v)\in\mathbb R\times K`$, locally finite in mass on bounded time ranges. The table is invariant under real translations by construction. We claim it is invariant under translations by $`F`$. This applies to the whole process and also to any one of the above selections on the event of positive rate.

Translation by $`K`$ simply shifts both positions in a difference. To compare the cells of $`K`$ in $`d^{-1}K`$, multiply both coordinates by $`d`$ and apply [exact transfer (1)](../prime-atoms/transfer.md#1-exact-transfer-of-every-atom) to the ordinary process so obtained. Each of these cells, after removing its finite offset, corresponds to a residue projection in these new units. For the displacement $`(h,v)`$ in the cell the normalized atom mass equals the parent mass at $`(dh,dv)`$, independently of which residue is used. Thus all the cell tables agree. This proves the claim by the exhaustion. The same reasoning shows that an observed pair recurs exactly in its ordinary cell if and only if it does in any enlarged cell containing that ordinary cell, with the tests taken in the appropriate units.

In particular this table is a measurable function of the joint translation component. Indeed it takes values in a standard Borel space of locally finite measures, and its integrals against a countable determining family, truncated if necessary, are translation invariant.

Every actual pair in the ordinary cell with exact recurring displacement therefore has recurring finite displacement. In a finite component the countable table is fixed. A displacement from that table has a finite part on a fixed countable list. In any bounded integer time window, any value on this list which is actually seen as a finite difference is an atom of the finite displacement measure there, almost surely. This follows by discarding countably many tests of mean count zero. Exhaust the time axis by such windows. Since recurrence of a full displacement also implies recurrence of its real part by projection, this proves

```math
Y_E\subset Y_R\cap Y_F. \tag{3}
```
