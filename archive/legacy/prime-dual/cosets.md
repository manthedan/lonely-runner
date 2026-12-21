# Every occupied rational coset has positive rate

[Results](README.md) · [The drift](drift.md) · [Coordinates](coordinates.md)

Use the [component and reference](classes.md#3-a-collision-estimate) of one marked positive class, with its [drift](drift.md#3-intrinsic-data) $`u`$ of rational support $`U`$. Throughout we regard the countable span of $`\Gamma_\omega`$ and $`U`$ as discrete except where we specify coordinates.

## 1. Splitting the class

Split the class by finite-coordinate cosets of $`U`$. This is a measurable equivariant partition on almost every sample. Indeed for each marked class one can read its marked component by the measurable component map. The restrictions $`w_C>1/k`$ exhaust these classes and changing the threshold does not change the component law at a given sample outside a null set, since it only conditions on invariant events. The drift is intrinsic under translations and rational dilations by [the drift calculation](drift.md#3-intrinsic-data).

Apply [the general marking argument](classes.md#1-marking-classes), retaining all other points as singletons. Each coset has a rate per unit $`G`$ volume, also giving its rate per unit $`F`$ volume on $`I=[0,1)`$. All nonsingleton cosets have positive rate. We claim that even a solitary point in one of these cosets cannot occur in the marked class.

By (7) and (8), $`Z_z`$ is uniformly tight modulo $`U`$ in the discrete rational quotient. In fact the centers have images in a finite set there, since in any rational coordinates for $`V/U`$ both their finite and real images remain in compact sets, and the diagonally embedded rational lattice is discrete. Fix a compact open subgroup $`B=j!K`$ and $`\epsilon>0`$. Take a finite list $`D`$ in this discrete quotient missing $`Z_z\bmod U`$ with probability at most $`\epsilon |B|`$ uniformly in $`z`$.

For $`A_n=(n!)^{-1}K`$ consider members of the marked class in $`I\times A_n`$ that are alone among members of this class in the corresponding $`B`$-cell in this window. Each such member is the reference at every $`z`$ in its cell. Thus, outside the cosets obtained by adding $`D`$ to the reference coset at zero, these isolated members have expected count at most $`\epsilon |A_n|`$, by integration over $`A_n`$. Within the list at most $`|D|`$ of them can be in singleton cosets.

The rate of members sharing their $`B`$-cell with some other member in $`I`$ tends to zero as $`j\to\infty`$, in each typical marked component. Indeed count these members in $`I\times K`$, apply dominated convergence by distinct finite coordinates and finite expected count there, and use stationarity in $`F`$. Dividing by $`|A_n|`$ and sending $`n\to\infty`$, then letting $`j\to\infty`$ and $`\epsilon\downarrow0`$, proves zero rate of singleton cosets in $`I`$ inside this class. This works on every integer translate of $`I`$ by the same argument with the corresponding reference. Countable exhaustion and the marking thresholds prove the claim almost surely.


## 2. The selected coset

In particular $`r\ge2`$ almost surely. Otherwise a rational basis vector $`v\in F`$ of $`U`$ has an inverse in $`F`$ by (9). Every nonzero rational multiple of $`v`$ then has unit $`p`$-coordinate at all but finitely many primes. Such elements form a Haar null set. On $`K`$ this follows by independence and divergence of $`\sum_p 1/p`$, and then use an exhaustion by $`A_n`$. No observed finite displacement can belong to this set almost surely by the product pair law. This contradicts the pairs in a positive-rate coset.

Mark one of the positive cosets as in [the marking construction](classes.md#2-restrictions-and-component-laws), first imposing a positive threshold on its rate. In this law write $`w>0`$ for that rate. The coset keeps its parent class marked. Almost every marked $`F`$-component projects to a parent component on forgetting the coset. Indeed, after summing over the choices, the parent law with the same threshold has been weighted by a bounded invariant function, by (5).

In this marked component let $`W_z`$ be the reference displacement in the coset, using the same rule. The error $`W_z-Z_z`$ is uniformly tight in the discrete rational span. It is the difference of two reference changes having fixed laws. Thus for any rational projection $`V\to U`$, the images of $`b(z)`$ center $`W_z`$ up to a uniformly tight error in $`U`$. To see this extend the projection to the whole countable span, keeping $`U`$ fixed. In any chosen rational basis of $`U`$ the projected centers still satisfy (8) with a compact error in the finite coordinates and bounded real coordinates.

In fact $`U`$ is the rational span of the observed finite differences in the selected coset in this component. The span is fixed almost surely since it is invariant, with membership tested in the countable group. In the quotient by this span the projected centers are confined to a fixed finite set, so (8) forces the drift to lie in the span tensored with $`F`$. Use minimality of $`U`$.
