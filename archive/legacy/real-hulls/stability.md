# Small neighborhoods without unipotent lines

[Profiles](profiles.md) · [Coding](coding.md)

Fix the group $`V`$ of [Profiles](profiles.md) and a compact family $`\mathscr H`$ of closed subgroups of $`V`$ none of which contain a unipotent line. Use the usual topology of closed subgroups. In particular any limit of elements of a converging sequence belongs to the limiting group.

## 1. A compactness bound

Let $`J`$ at the finite places in $`S`$ be the compact open group of matrices congruent to identity modulo $`\ell^2`$ in each factor. We claim that there is $`a>0`$ with the following properties.

* In a member $`H`$ of $`\mathscr H`$, any element with finite part in $`J`$ and real shear of norm $`\le a`$ has zero real shear.
* Under **any** transformation $`C`$ by a common positive scaling on the real shears and by conjugation separately at the finite factors, with $`C(H)\in\mathscr H`$, the images of all these elements lie in a single compact set depending on $`\mathscr H`$.

For the first assertion, otherwise choose elements whose real shear parameters tend to zero through nonzero values. Take a convergent subsequence of their normalized directions and groups. Integer powers can approximate any given real parameter in this direction with the finite parts tending to identity. Indeed choose the integer a multiple of $`\prod_{\ell\in S}\ell^m`$ with $`m`$ growing sufficiently slowly and round the desired multiple to this mesh. The finite powers tend uniformly to identity in $`J`$ by the binomial formula. The limiting subgroup contains a real unipotent line, a contradiction.
For the second assertion take logarithms of the initial finite parts in $`J`$, and conjugate the logarithms by the same matrices as the group elements. Write $`X_\ell`$ for these conjugated logarithms. Their eigenvalues have local norm at most $`\ell^{-2}`$ by the convergent logarithm series on $`J`$. With the other places set to identity, $`\exp(tX_\ell)`$ belongs to the image group for every $`t\in\mathbb Z_\ell`$ by simultaneous integer powers and the Chinese remainder theorem.

An unbounded sequence of these matrices $`X_\ell`$ at one place has a subsequence with $`s_n X_{\ell,n}\to N\ne0`$ for $`s_n\to0`$ in $`\mathbb Q_\ell`$. Every component of $`N`$ is nilpotent by the eigenvalue bound. For each $`t\in\mathbb Q_\ell`$ the matrices $`\exp(t s_n X_{\ell,n})`$ belong to the corresponding groups eventually, and tend to $`\exp(tN)`$. To verify convergence, near a fixed nilpotent matrix of size $`r`$ the $`r`$-th powers have arbitrarily small norm, so the exponential series has uniformly small tails by grouping powers in runs of length $`r`$. Taking a subsequence of groups gives the forbidden line.

Thus all the $`X_\ell`$ are bounded. Their exponentials and inverses are bounded too. For example by Cayley–Hamilton, for $`r\times r`$ matrices in this bounded set the norm of the $`j`$-th power is at most $`C_\ell\ell^{-2j}`$. Apply the recurrence with each coefficient of order $`k`$ bounded by $`\ell^{-2k}`$ and choose $`C_\ell`$ for the initial powers. This proves the compactness bound.
## 2. Two good samples

Take a compact set $`\mathcal K`$ of sample points on which the profiles and $`H_x`$ are continuous and the latter belong to $`\mathscr H`$. Use the conull set in (6), including all its $`P`$ translates. We work in a separable metric model of the base with its countable coordinates, and the quotient topology in each lattice variable. By Lusin's theorem such sets exist with arbitrarily large probability if there are almost surely no unipotent lines.

At infinity write relative matrices near the real shear group in the form

```math
b_\infty=U(z)P_-,\qquad
U(z)=\begin{pmatrix}1&z\\0&I\end{pmatrix}, \tag{7}
```

where $`P_-`$ is lower block triangular. This factorization is continuous when the lower-right block is invertible. Use the maximum of entrywise norms over the factors. Under $`T^j`$ the parameters $`z`$ multiply by $`p^j`$, and the distance of $`P_-`$ to identity does not increase.

Take any fixed bound $`M`$ on the gap $`k-j`$ between two times and any fixed compact range for the finite conjugating matrices at $`S`$ between these times. Decrease $`a`$ from §1 if necessary to have $`0<a<1`$. Take $`x_1,x_2`$ at time $`j`$ and let their lattice variables differ by right multiplication by $`b`$. Suppose

1. $`x_1,x_2`$ and their images at time $`k`$ belong to $`\mathcal K`$. The action at $`S`$ on the interval is the same for both points.
2. $`\|z\|\le a`$ and $`b_S\in J`$.
3. The bases and the profile rays are sufficiently close, and $`P_-`$ and $`b_{S^c}`$ at the remaining finite places are sufficiently close to identity.
Then at time $`k`$ the new real shear parameter has norm $`\le a`$ and the conjugated $`b_S`$ belongs to a fixed compact set $`B_\mathscr H`$. This last set is **independent** of $`M`$ and the compact range for the conjugating matrices. The closeness tolerances in 3 can depend on both. Here bases refer to the base variables $`\theta`$ in the action.

Indeed take for $`B_\mathscr H`$ a compact neighborhood of the bound in §1. If the conclusion fails for tolerances tending to zero, pass to limits of the four points, the gap, the local conjugations, and the relative matrices. In the limit the initial two base variables coincide and the two points differ only by $`v=(U(z),b_S)\in V`$. Their profiles agree, so $`v`$ belongs to the first stabilizer by (6). The limiting conjugation carries this stabilizer to the limiting one at the later time, by continuity and (6). Both belong to $`\mathscr H`$. Thus the limiting conjugate has zero real shear and lies strictly inside the chosen finite bound, a contradiction.

In applying this assertion, agreement of sufficiently many initial base coordinates suffices for the base tolerance. For the tolerance on the remaining finite places it suffices to require integrality with integral inverses there and fixed congruences at finitely many further places.
