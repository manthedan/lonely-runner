# A covering bound for an entire group of linked classes

[Results](README.md) · [Rational maps](maps.md)

## 1. The classes to be removed

Use the [interval covering assumptions](../tight-erosion/README.md#1-results) with interval lengths $`\ell_i=2/x_i`$ and mean coverage $`m`$. Two positive real classes belong to the same block if they satisfy [the link condition (4)](counts.md#1-directions-and-notation) at **some** nonzero real scale. We prove almost surely

```math
\sum_{C\text{ in the block}} W(C)\le m-1, \tag{16}
```

where $`W(C)`$ is the rate of total length in $`C`$. The scales may depend on the sample. By [the rational map theorem](maps.md) the same partition is obtained by allowing any nonzero rational linear map taking one drift to a multiple of the other.

Mark an ordered finite tuple of distinct positive real classes in one block, above a fixed positive rate threshold. For each class also mark an ordered nonempty finite list of distinct occupied cosets of its direction space above a second positive threshold. Use summation over choices and normalization for a positive total, as in [the direction and coset construction](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). These markings are measurable. For example the existence of a link between two spaces is tested by the countable list of possible ratios of nonzero elements of their rational spaces. They are also transported bijectively by every residue projection, including the links. Fix the common rational dimension $`r\ge2`$ and the selected speed intensity measures. All statements use almost every value of these parameters. The projection law and factorial product law for a selected coset hold by [the marked tuple argument](../prime-lattices/classes.md#1-marking-a-tuple) with the real class and coset rate invariance just cited. The full process also has its original speed intensity almost surely in every such disintegration by domination and constancy of this intensity over real components.

Index the marked cosets by $`1\le j\le k`$ and attach subscripts $`j`$ to their direction data. Write $`c_j`$ for the point rate, $`w_j`$ for the weight in lengths and

```math
H_j=((U_j)_{\mathbb R}/\mathbb R u_j)\times(U_j\otimes\mathbb A_f),
  \qquad
\mathcal D_j=\{(v,\iota_j(v)):v\in U_j\}
\subseteq\mathbb R\times H_j
```

for the [hidden space and full lattice](../prime-hidden/coordinates.md#1-the-space-and-its-volume). Use the indicated Haar measures, giving each lattice covolume one. The actual points in coset $`j`$, with their hidden locations, lie in one uniform translate of $`\mathcal D_j`$ in the real ergodic extension. All coordinates can be realized simultaneously, as in [the extension for a tuple](../tight-erosion/pairs.md#1-selecting-cosets). The finite product of the individual hidden spaces suffices for that proof, by joint tightness and uniqueness up to separate translations.

## 2. Observations available in the pair law

Let $`\mu_j=f_j\,dy`$ be the distribution of the hidden location at a typical point of coset $`j`$ in a marked component. Use its [Fourier bodies and modules](../tight-erosion/windows.md#1-local-shapes)

```math
K_{j,\infty},\qquad K_{j,f}=\prod_p K_{j,p},
  \qquad V_j=|K_{j,\infty}\times K_{j,f}|.
```

They are taken separately for each coset.

We use [the hidden pair identity (3)](../tight-erosion/pairs.md#2-finite-sets-of-places) for two points of the first coset. For a bounded test $`w`$ of their hidden locations together with component data and a bounded compactly supported gap test $`g`$, the identity is

```math
\mathbb E\sum_{a,b\ \text{in coset }1,\ a\ne b,\ 0\le s_a<1}
g(s_b-s_a) w(y_a,y_b)
  =c_1^2\int g(s)\,ds\,\mathbb E\iint w\,d\mu_1\,d\mu_1. \tag{17}
```

Here is the exact observation rule for using this argument across linked classes.

At a fixed finite set of places, use any bounded measurable statistic of the selected marginals there, the numbers $`\int f_j^2`$, the physical spaces and their drifts, and the two locations at those places. Require that the statistic be intrinsic in rational coordinates, independent of the separate translations and unchanged on simultaneous multiplication of all locations and location laws by $`1/p`$ at the observed places for each prime $`p`$. Hold the physical spaces, drifts and numbers $`\int f_j^2`$ fixed in this test of invariance. Require continuity in the pair of locations outside a set of $`\mu_1^{\otimes2}`$-measure zero in almost every component.

Indeed, in any one component at most $`kr`$ primes per observed place can affect any of these marginals by conditioning, by [the visibility bound](../prime-rank/README.md#1-the-theorem) applied to the joint observation at the finite set for each coset. At all other primes the new marginals are the old ones transported by the stated simultaneous scaling up to translation. The squared density integrals are unchanged by [the density identity](../prime-hidden/partitions.md#2-equidistribution-on-all-height-sets), and the physical data are unchanged. Thus the harmonic argument for (17) applies with a bounded number of exceptions, also for these tests.

For clarity, insert the agreeing prime count divided by $`\sum_{p\le P}1/p`$ and project. The error from the exceptional primes is at most a constant times the reciprocal of this sum per pair, even when the exceptions vary with the component. This gives [the rescaling identity (2)](transport.md#3-constancy-in-the-gap) and constancy of the density in the gap on each half-line. Broad windows identify both constants as in [the evaluation by independent locations](../tight-erosion/pairs.md#3-determining-the-constants), by the ergodic theorem on successive subintervals and uniform integrability of the squared normalized counts. This proves (17).

Bounded functions of countably many component statistics of the permitted kind can now enter (17) by the monotone class theorem. We can also take bounded pointwise limits of the location tests. In particular each $`V_j`$ is available by [the volume recovery formula (5)](../tight-erosion/windows.md#3-the-absolute-volume) on **that** marginal, even though a local volume alone need not be invariant.

## 3. Comparing the scales without fixing them in advance

For each $`j`$ take any positive link $`d`$ from the first coset's class to class $`j`$ and write $`M_d`$ for multiplication on the rational spaces, $`\bar M_d`$ for its action on the real quotients. We use [the uniqueness up to rational factors](maps.md#3-the-kernel-of-the-seminorm). At each finite prime let $`e_p`$ be the least integer with

```math
p^{e_p}M_d K_{1,p}\subseteq K_{j,p}
```

and write $`m_{j,p}`$ for the index in $`K_{j,p}`$ of the module on the left. The least integer exists by compact openness. The index is independent of the link because changing $`d`$ by a rational factor changes $`e_p`$ by the opposite valuation and multiplies the module by a unit. Moreover $`e_p=0`$ and $`m_{j,p}=1`$ for all sufficiently large $`p`$, since the modules are eventually integral in rational bases and $`M_d`$ is rational invertible in these bases. Put

```math
d_j=d\prod_p p^{e_p},\qquad N_j=\prod_p m_{j,p}.
```

Then $`d_j`$ is a positive link, independent of the original choice, and

```math
M_{d_j} K_{1,f}\subseteq K_{j,f}
  \quad\text{with index }N_j.
```

Use $`d_1=1`$. In particular $`N_j`$ is recovered from the separate place statistics $`m_{j,p}`$, each permitted in §2 since common scaling cancels.

At infinity the two numbers

```math
R_j=\frac{|\bar M_d K_{1,\infty}|}
{d^{r-1}|K_{j,\infty}|},\qquad
T_j=\frac{\|\bar M_d\|_{K_{1,\infty}\to K_{j,\infty}}}{d}
```

are likewise independent of the choice and use only permitted comparisons. The norm uses the gauges of the two bodies. The scale itself satisfies

```math
d_j^r=\frac{V_1 N_j}{V_j R_j}. \tag{18}
```

Indeed the map on the full spaces multiplying physical time by $`d_j`$ and sending the hidden coordinates by $`\bar M_{d_j},M_{d_j}`$ sends $`\mathcal D_1`$ bijectively to $`\mathcal D_j`$. It therefore preserves volume. The image of $`[0,1]\times K_{1,\infty}\times K_{1,f}`$ has volume $`d_j^r R_j V_j/N_j`$. This proves (18). We have recovered both $`d_j`$ and $`d_j T_j`$ from permitted countable statistics. All local tests are measurable, for example by enumerating ratios in the rational spaces, using the first link in the enumeration and testing inclusions of lattices and convex bodies. Independence of the choice is what allows such tests even if the enumeration changes after projection.

## 4. A common short vector

Fix $`\gamma>0`$. For each coset put

```math
D_{j,n}=nK_{j,\infty}\times (n!)^{-1}K_{j,f}.
```

These sets increase to $`H_j`$, and the probability of $`y'-y\in D_{j,n}`$ under $`\mu_j^{\otimes2}`$ is a permitted component statistic by imposing finitely many local conditions and taking the decreasing limit. Hence there are fixed integers $`n,M\ge1`$ such that the event $`\mathcal E`$ given for every $`j`$ by

```math
V_j\le M,\qquad d_j\le M,\qquad d_j T_j\le M,\qquad
\mu_j^{\otimes2}\{y'-y\in D_{j,n}\}>1-\gamma
```

has positive probability and can enter (17). Every such component admits $`t_j`$ with $`\mu_j(t_j+D_{j,n})>1-\gamma`$ by averaging.

Let $`J\ge1`$ be an integer. Apply (17) with event $`\mathcal E`$, positive gap below $`1/J`$, and location difference in $`J^{-1}K_{1,\infty}\times K_{1,f}`$. This is a decreasing limit over finite sets of places, where real boundaries have zero probability under the independent pair law by absolute continuity. The result is strictly positive, since two independent locations have positive probability of difference in each neighborhood of zero. Choose a component of $`\mathcal E`$ with a nonzero vector from the first lattice

```math
(v,\iota_1(v)),\qquad 0<v<1/J,\qquad
\iota_1(v)\in J^{-1}K_{1,\infty}\times K_{1,f}.
```

This is the same use of the pair law as in [the single-class argument](../tight-erosion/coverage.md#2-finding-a-displacement). In every other lattice we get a nonzero vector

```math
(d_jv,\iota_j(d_jv)),\qquad
0<d_jv<M/J,\qquad
\iota_j(d_jv)\in (M/J)K_{j,\infty}\times K_{j,f}.
```

Let $`b`$ bound all interval lengths. In this component the probability that coset $`j`$ covers zero from outside the indicated translated hidden window is at most $`2bc_j\gamma`$ by its intensity. A point in $`[-b,b]\times(t_j+D_{j,n})`$ gives $`J`$ distinct points of its full lattice translate by adding the first $`J`$ nonnegative multiples of the vector. They all lie in

```math
[-b-M,b+M]\times(t_j+D_{j,n+M})
```

by convexity and closure of the finite module under integer multiples. The expected number of full lattice points there is the volume, bounded by $`C=2(b+M)(n+M)^{r-1}((n+M)!)^r M`$, by uniformity of the translate. This bounds the probability of any point in the original region by $`C/J`$.

Since the line is covered and the complementary intervals have fixed mean multiplicity $`m-\sum_j w_j`$, this gives

```math
1\le m-\sum_j w_j+2b\gamma\sum_j c_j+kC/J.
```

The component may depend on $`J`$. All the displayed constants are fixed. Let $`J\to\infty`$ and then $`\gamma\downarrow0`$. Exhausting tuple sizes and thresholds proves (16), since every occupied coset has positive rate and the coset weights sum to the class weight.

## 5. Pair intensities

Let $`\mathcal B`$ range over the blocks of positive classes and put $`W(\mathcal B)=\sum_{C\in\mathcal B}W(C)`$. For a bounded Borel set $`I`$ of real gaps, the expected length-weighted ordered pair mass within blocks per unit root time is

```math
\mathbb E\!\!\sum_{\substack{0\le s_i<1,\ j\ne i\\
C_i,C_j\ \text{in one block}}}
\ell_i\ell_j\,1_{\{s_j-s_i\in I\}}
  =|I|\mathbb E\sum_{\mathcal B}W(\mathcal B)^2
  \le |I|\,m(m-1). \tag{21}
```

Indeed the relation is invariant on retained pairs under projection. Thus its weighted pair density is constant on each half-line by the argument of [the rescaling identity](transport.md#3-constancy-in-the-gap), omitting the third-point test. One can first require both endpoint classes to have point rate above a fixed positive threshold, also invariant. In that case only finitely many classes occur. The weighted pair counts in a broad square $`[0,T)^2`$ divided by $`T^2`$ converge to the sum of the squared truncated block weights by the rate limits, since the diagonal is negligible. The convergence holds in mean by uniform integrability from the full product pair law, and by symmetry both constants are the same. Now let the threshold decrease to zero. This proves the equality by monotone convergence. The inequality uses (16) and $`\sum_{\mathcal B}W(\mathcal B)\le m`$.

In particular (21) bounds the pair intensity admitting a third point at **any** ratio in a prescribed countable list by [the triple theorem](counts.md#4-application-to-real-ratios).
