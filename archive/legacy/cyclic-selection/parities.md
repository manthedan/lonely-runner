# Three and four marks

[Main results and proof index](README.md)

We continue [the proof of the supported theorem](lattice.md). In the minimal failure, every global site has cost above one. A facet containing a supported site has no other global site.

## 6. Separation and reflection

**Separation from zero.** There is no rational polynomial $`P`$ of degree at most $`m-1`$ vanishing at every supported site and nonzero at zero. Indeed, for large primes $`p`$ avoiding the denominator, the numerator of $`P(0)`$ and all sublist saturation indices, take $`\lceil p\lambda_i\rceil-1`$ copies of each column. If a nonempty subset has sum $`u\in p\Gamma`$, then $`u/p`$ is supported. It belongs to the lattice generated on that subset since its class in the saturation quotient is killed by $`p`$, and the real counts have strict upper slack. Pointedness gives $`u\ne0`$.

In lattice coordinates, the function over $`\mathbb F_p`$ of the subset indicators

```math
\prod_{j=1}^3(1-u_j^{p-1})\,
P\left(\binom{u_1}p,\binom{u_2}p,\binom{u_3}p\right)
```

therefore vanishes except at the empty set. Indeed for $`u_j=pv`$ the binomial coefficient equals $`v`$ modulo $`p`$ by formal expansion. Each binomial factor has Boolean degree at most $`p`$ by extracting the coefficient of $`z^p`$ from the product over copies $`s`$ of $`1+X_s((1+z)^{(v_s)_j}-1)`$. This works for negative coordinates by formal series. The total degree is at most $`3(p-1)+(m-1)p`$, below the number of indicators for large $`p`$. Every monomial then omits a variable, so the alternating sum over all subsets vanishes, a contradiction. In particular the affine hull of the supported sites contains zero.

**Four-point reflection.** Let $`x_1,\ldots,x_4`$ be distinct supported sites with even sum in $`\Gamma`$. At least one of the four sites

```math
y_i=\tfrac12\sum_j x_j-x_i \tag{5}
```

is supported. Here and below the same statement is used for any pointed half-open box in which every global site is allowed.

We give details of the boundary convention. Shrink the upper bounds slightly to form a closed zonotope $`Z`$ retaining the inputs with strict upper slack. Suppose none of the outputs is allowed. For each output outside $`Z`$ strictly separate it by a form $`f_i`$. For any remaining output use a nonzero supporting form $`f_i`$ nonpositive on the cone, vanishing at the output and strictly negative at all four inputs. At zero such a form exists by pointedness. Every other such output is an unsupported global site on a facet, and the negative of its facet normal works by [Section 5](lattice.md#5-facets-carrying-a-supported-site). In the all-global convention the only possible remaining output is zero.

Rescale the forms by the absolute coefficients of a nontrivial dependence, giving $`\sum_i\sigma_i f_i=0`$ with signs $`\sigma_i=\pm1`$ and permitting zero forms. Write $`g_i=\tfrac12\sum_j f_j-f_i`$. The [four-point support-function inequality](../three-colors/saturation.md#1-a-four-point-transformation) gives

```math
\sum_i h_Z(f_i)\le\sum_i f_i(y_i)=
  \sum_i g_i(x_i)\le\sum_i h_Z(g_i)\le\sum_i h_Z(f_i).
```

Thus no strictly separating form survives and each $`g_i`$ supports at $`x_i`$. Its support value must be zero since a positive value on any column would allow an increase at the input by upper slack. Every surviving nonzero $`f_j`$ is strictly negative on every input. If some $`f_i`$ were zero we would have $`g_i(x_i)<0`$. Thus all are nonzero. Now $`g_i(x_i)=0`$ gives

```math
-f_i(x_i)=\sum_{j\ne i} -f_j(x_i).
```

All terms are positive, so the signed dependence evaluated at $`x_i`$ requires all three signs $`\sigma_j`$ with $`j\ne i`$ to be opposite to $`\sigma_i`$. This cannot hold for every $`i`$. This proves (5).

The [affine-label argument](../cyclic-colors/labels.md#2-lifting-labels-to-an-affine-function) therefore applies to the supported sites. The only geometric requirements there are closure under integral midpoints and a reflection output for four distinct inputs of even sum. The first follows because distinct supported sites have interior midpoint by Section 5. Moreover the [supported saturation theorem](../three-colors/saturation.md#3-corollaries-and-boundary-variants) applies, since there is an interior site. Hence the differences of the supported sites generate the full lattice on their real span. Together with the affine-hull conclusion, this implies that **zero is an integer affine combination of supported sites**.

## 7. Three marks

Write the two attained colors as $`a,b`$. By Section 6 the lattice $`D`$ of site differences is saturated, all supported sites lie in $`D`$ and $`\chi(D)=\langle b-a\rangle`$. Write $`d`$ for the order of $`b-a`$. We have $`d\ge3`$ since both colors avoid zero. If $`d=3`$, identify this image with $`C_3`$ and extend the resulting character of $`D`$ to $`\Gamma`$ by a direct complement, available by saturation. Applying the known supported theorem for order three to these new marks would produce a supported site with color zero, impossible.

For $`d\ge4`$, identify $`b-a`$ with $`1`$ in $`C_d`$ and subtract the image of $`a`$. The labels on $`S`$ are now zero and one. Since $`3<d`$, the [interval argument](../cyclic-colors/labels.md#2-lifting-labels-to-an-affine-function) and Section 6 give a rational affine function $`f`$ taking those exact values on $`S`$. At the origin $`f(0)`$ is an integer congruent to the relabeled color of zero by the integer affine combination from Section 6. This differs from both displayed labels modulo $`d`$. Thus $`f(f-1)`$ separates the supported sites from the origin in degree two, contrary to Section 6. This proves (1) at $`m=3`$.

## 8. Compression to seven columns

Suppose $`m\ge4`$. We may now average global lattice points without requiring a supported representation in the averaging step. Shrink each weight to $`\rho_i<\lambda_i`$ with $`M=\sum\rho_i>m+2`$. On the finite nonzero lattice points $`w`$ of the hull of zero and the columns, consider nonnegative weights $`\mu_w`$ and allocations

```math
\sum_i a_{iw}v_i=\mu_w w,\quad 0\le a_{iw}\le d_{iw},\quad
\sum_i d_{iw}=\mu_w,\quad \sum_w d_{iw}=\rho_i,
  \qquad d_{iw}=0\ \text{unless }v_i\text{ lies on the minimal face of }w.
```

Here faces refer to the original cone $`K`$. The original list is feasible and the allocation set is compact. The total is $`M`$, and any counts $`0\le b_w\le\mu_w`$ pull back to counts $`\sum_{w:\mu_w>0} (b_w/\mu_w)a_{iw}\le\rho_i`$ in the original system, preserving the point and not increasing cost. In particular **every $`\mu_w<1`$** by the cheap-site exclusion of Section 4.

Minimize $`\sum_w\mu_w\|w\|^2`$. Write $`E`$ for the positive-weight columns. Then

```math
\operatorname{conv}(\{0\}\cup E)\cap\Gamma=\{0\}\cup E
  \quad\text{and all these points are vertices}. \tag{6}
```

Indeed if a nonzero point there is $`y=\sum_{w\ne y}\theta_w w`$ with $`w\in E`$, $`\theta_w\ge0`$, $`0<s=\sum\theta_w\le1`$, reduce each contributing weight by $`\epsilon\theta_w/s`$ for small $`\epsilon>0`$ and add weight $`\epsilon`$ at $`y`$. Move the corresponding fractions of the $`d`$ allocations to $`y`$. For the $`a`$ allocations reduce them in the same proportions but send only $`s`$ times the released amounts to $`y`$. This preserves the constraints since each contributing $`w`$ lies on the minimal face of $`y`$. Strict convexity including zero gives a decrease in the objective as in Section 3, proving (6).

No two vertices have the same parity, by their midpoint. Thus $`|E|\le7`$, and since $`M>m+2`$ and all weights are below one, **$`m=4`$ and $`|E|=7`$**. The column parities are the seven nonzero elements of $`\Gamma/2\Gamma`$. Each plane contains at most three columns by the same argument in its plane lattice. Two in a plane by themselves form a basis of the plane lattice, by the empty triangle with zero. Three have the form $`u,v,u+v`$ with $`u,v`$ a plane lattice basis by (6) and the polygon argument of Section 3. Every such triple has mass above two since the four other weights are below one. Thus $`w=u+v`$ is available by positive counts on this triple as in Section 4.

Every nonzero lattice site in the compressed half-open sum is supported in the original system. In the interior this follows directly by pullback. On an original facet, the compressed columns there must include a triple, since one or two cannot give a site with all weights below one by (6). Their mass is above two, so the original facet mass is above two by the $`d`$ allocation constraint. The original facet therefore has a supported site by ordinary selection, and Section 5 says this is its only global site. In particular all compressed global sites have colors in $`\mathcal A`$ and avoid zero.

## 9. Every affine parity plane has at least two colors

Work now entirely with the compressed list. Its ambient lattice remains $`\Gamma`$ and $`\chi:\Gamma\to C_q`$ is onto, $`q\ge4`$. Write $`S'`$ for the nonzero sites of the compressed half-open sum. All eight parity classes occur even among the open sites. Indeed subtract a representative of any class and halve the box. The total is above three, the mass off any plane exceeds $`3/2`$ and off any line exceeds $`5/2`$. Thus ordinary strict covering applies. The open sites affinely span and their differences generate $`\Gamma`$, since their differences span modulo two and [saturation](../three-colors/saturation.md) applies.

Take any affine parity plane. Its preimage is a coset of an index-two lattice $`\Delta\le\Gamma`$. To analyze open sites there, subtract a representative of this coset, double each of the four columns outside $`\Delta`$ and halve its weight. This keeps the same translated open image and gives a list in $`\Delta`$ of total above $`6-4/2=4`$. The line caps one persist. A plane with mass above two must contain a triple. In a triple $`u,v,u+v`$ either two columns are doubled, giving new mass below two, or all lie in $`\Delta`$. The latter can occur for at most one triple since only three columns are in $`\Delta`$. Every plane has mass below three, so ordinary strict covering and the [degree-one moment theorem](../lattice-trace/moments.md) apply in $`\Delta`$.

If no plane is heavy, the open sites in the coset span affinely. Their differences generate $`\Delta`$ by saturation, so constant color is impossible since $`q>2`$. Otherwise let $`P`$ be the unique heavy plane. Then the real span of the differences contains $`P`$ by the same moment theorem. A constant color on the coset's open sites would force $`\chi`$ to vanish on $`\Delta\cap P`$ by saturation. But the triple in $`P`$ consists of columns in $`\Delta`$ and has mass above two in the original compressed list. Its available site $`u+v`$ lies in $`\Delta\cap P`$ and would be a global zero, contrary to Section 8. Thus **no affine plane of parities has a constant color**.

If $`q`$ is even the two parity classes of the character each give an affine plane of parities. Each requires at least two colors, already impossible.

## 10. Odd orders

We have $`q\ge5`$ odd. We first dispense with $`q=5`$. Let $`H=\ker\chi`$, $`N=5^k`$. Take $`\lceil N\mu_w\rceil-1`$ copies of each compressed column in

```math
G=\Gamma/NH\simeq C_N^2\oplus C_{5N}.
```

Choose a nonzero color $`b`$ absent from $`S'`$, and $`g\in\Gamma`$ with $`\chi(g)=b`$. In the group algebra over $`\mathbb F_5`$ consider

```math
(1-[-Ng])\prod_{\text{copies }v}(1-[v]).
```

Its identity coefficient is one, since any contributing nonempty subset of the copies, divided by $`N`$, would give a global site of color zero or $`b`$. The first factor is $`(1-[-g])^N`$. Hence this product has augmentation degree above $`7N-3`$ for large $`N`$, since the number of copies is at least $`NM-7`$ and $`M>6`$. It vanishes by the [prime-power group algebra calculation](../three-colors/prime-power.md), impossible.

Now $`q\ge7`$. The colors of $`S'`$ have generating differences by Section 9. If there are just two, relabel them by $`0,1`$. If there are three in arithmetic progression, relabel by $`0,1,2`$ since their step generates $`C_q`$. In either case the permutation is affine and $`3\cdot2<q`$, so the interval argument of Section 7 gives a rational affine function taking those labels. Here integral midpoints remain nonzero by pointedness, and (5) applies with all global sites allowed. Since the differences generate $`\Gamma`$, zero is an integer affine combination of sites. Thus the product of the affine factors for the attained labels separates the sites from zero in degree at most three. The Boolean argument of Section 6 applies directly to all global sites of the compressed list, using $`M>6`$ and requiring no saturation indices. This is impossible.

Consequently there are three distinct colors $`a,b,c`$ in no arithmetic progression. Distinct colors cannot share a parity, since the integral midpoint would give a progression. All eight parities thus have unique colors and no affine plane is monochromatic.

Suppose three distinct parities of color $`a`$ sum to a parity of color $`b`$. Applying (5) to one site in each of those four parities gives

```math
3(a-b)=0\qquad\text{or}\qquad 3a-b=2c. \tag{7}
```

Indeed subtracting any input of color $`a`$ from the half-sum would give the forbidden midpoint color of $`a,b`$. Subtracting the input of color $`b`$ gives doubled color $`3a-b`$, which cannot equal $`2a`$.

No color occupies four parities. Otherwise these four form an affine basis since they do not form a plane. Their four triple sums exhaust the complement and must all differ in color from $`a`$ by Section 9. Apply (7) with both $`b`$ and $`c`$. Both order-three alternatives cannot hold since the differences generate $`C_q`$. If one holds, say $`3(a-b)=0`$, the other equation $`3a-c=2b`$ implies $`c=b`$. The two equations $`3a-b=2c`$, $`3a-c=2b`$ together also give $`b=c`$.

Any larger class would also violate the four-parity conclusion. The only possible sizes are now $`3,3,2`$. Name the first two colors $`a,b`$. Write $`A,B`$ for the sums in $`\Gamma/2\Gamma`$ of their respective three parities, and let $`C_1,C_2`$ be the two parities of color $`c`$. Since all eight parities sum to zero,

```math
A+B=C_1+C_2.
```

Thus either $`A,B`$ are the two parities of color $`c`$, or $`A`$ has color $`b`$ and $`B`$ color $`a`$ by Section 9.

In the first case (7) gives either $`3(a-c)=0`$ or $`3a-c=2b`$, and either $`3(b-c)=0`$ or $`3b-c=2a`$. If both order-three alternatives hold the differences do not generate. If neither order-three alternative holds, subtraction gives $`5(a-b)=0`$ and $`c=3a-2b`$, impossible by generation at order $`q\ge7`$. Suppose then $`3(a-c)=0`$, interchanging $`a,b`$ if necessary. The parities of colors $`a,c`$ in the first completed plane and $`b,c`$ in the other form two complementary affine planes. Choose two distinct parities of color $`b`$, the unique parity of color $`c`$ in the first plane, and the parity in that first plane summing with the three chosen ones to zero. This last parity is a different point of the first plane, hence of color $`a`$. Apply (5). Subtracting a color $`b`$ is forbidden by the midpoint rule. The other two outputs have doubled color $`2b\pm(a-c)`$. For one of these to equal $`2a,2b`$ or $`2c`$, it would be necessary that $`2(b-c)\in\langle a-c\rangle`$. Since $`q`$ is odd this forces $`b-c\in\langle a-c\rangle`$, contradicting generation.

In the second case (7) gives either $`3(a-b)=0`$ or both $`3a-b=2c`$ and $`3b-a=2c`$. The latter pair gives $`4(a-b)=0`$, impossible at odd order. Thus $`3(a-b)=0`$. Apply (5) to parities $`A,B,C_1,C_2`$. Subtracting a color $`c`$ gives a forbidden midpoint. The other outputs have doubled color $`2c\pm(a-b)`$. For one to be an attained doubled color we need $`2c=3a-b`$, $`2c=3b-a`$ or $`2c=a+b`$. The first two imply $`c=b`$ or $`c=a`$ by $`3(a-b)=0`$. The last is a forbidden midpoint. This is impossible.

This completes the induction and proves (1).
