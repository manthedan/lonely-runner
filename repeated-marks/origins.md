# Eliminating a change of scale

[Statements](README.md) · [Finite laws](finite.md)

## 1. A displacement table

By [Finite laws §2](finite.md#2-using-the-two-ratios), for $`\rho`$-almost every $`m`$ the independent samples from $`P_m^0`$ satisfy the conclusion (8) almost surely whenever they have a common successful triple. Work at such an $`m`$. All the choices from $`\Gamma_m`$ below are countable.

Fix two distinct nonzero label differences $`\beta,\gamma\in\Gamma_m`$. Call a point $`x`$ an anchor if there are points $`y,z`$ with

```math
B_y-B_x=\beta,\qquad B_z-B_x=\gamma
```

such that (2) holds. The points are unique. Write $`s_{x,v}=y_v-x_v`$ for $`v\in S`$. Almost surely all these numbers are nonzero by the original pair law.

For any $`\delta\in\Gamma_m`$, consider the event under $`P_m^0`$ that the root is an anchor and there is a point $`k`$ with $`B_k-B_0=\delta`$. Allow $`k=0`$ when $`\delta=0`$. If the event is null, almost surely no point in $`P_m`$ qualifies by (3). Otherwise condition two independent samples on this event. Their roots, their respective points for $`\beta,\gamma`$ and their points for $`\delta`$ are all matched. Hence (8) implies that the vectors

```math
((k_v-0)/s_{0,v})_{v\in S}
```

in the two copies are equal. Independent random variables on a standard Borel space that agree almost surely are constant almost surely.

Denote the common value by $`f(\delta)`$, with $`m,\beta,\gamma`$ understood. By (3), almost surely for **all** anchors $`x`$ and all points $`k`$ in the same component of the label graph we have

```math
k_v-x_v=s_{x,v}f_v(B_k-B_x)\qquad(v\in S). \tag{9}
```

The table satisfies $`f_v(0)=0`$ and $`f_v(\delta)\ne0`$ at every used nonzero difference. We can use measurable tables throughout, by taking the unique atom of the conditional law in the preceding construction when defined. The tables use only translation-invariant data.

## 2. An origin would violate stationarity

Suppose $`x,u`$ are two distinct anchors in one component, with $`B_u-B_x=\delta`$. Use (9) from each end. Then

```math
s_{u,v}=\chi_v(\delta)s_{x,v},\qquad
\chi_v(\delta)=-\frac{f_v(\delta)}{f_v(-\delta)}. \tag{10}
```

Take any other such pair $`\widetilde x,\widetilde u`$ in the same component with that same $`\delta`$. Since the label group is abelian,

```math
B_{\widetilde x}-B_x=B_{\widetilde u}-B_u.
```

By (9) and (10),

```math
\widetilde u_v-u_v=\chi_v(\delta)(\widetilde x_v-x_v).
```

In particular if $`\chi_v(\delta)\ne1`$ the point

```math
\frac{u_v-\chi_v(\delta)x_v}{1-\chi_v(\delta)} \tag{11}
```

in the local field $`k_v`$ is independent of the pair in this component. This also applies if there is just one such pair.

We justify choosing the graph component in a translation-invariant fashion. In the original law, give the graph components independent continuous uniform labels on $`[0,1]`$, conditionally on the configuration. This extension preserves both symmetries. By [Point Charts, Components §1](../point-charts/components.md#1-applying-the-theorem-on-a-component), every nonsingleton component has a label which is an atom in the mark rate conditional on the affine-invariant field of the extension. Indeed the conditional product pair formula for these additional marks rules out equality away from those atoms. Distinct components have different labels almost surely. List the atoms in decreasing order of mass with ties broken by label. This gives a countable list of components traveling with the sample, and includes every component needed in (10).

Now index $`\beta,\gamma,\delta`$ by our lists from $`m`$, fix a place $`v\in S`$ and a component index in this new list. The event that (11) is defined there is translation invariant. Its value, read from any eligible pair, is measurable and subtracting $`a`$ at $`v`$ subtracts $`a`$ from (11). If the event had positive probability, conditioning on it would give a translation-invariant probability measure on $`k_v`$. No such probability exists, since the field is noncompact. This argument uses invariance modulo null sets for each fixed shift. By countability, almost surely $`\chi_v(\delta)=1`$ at all uses of (10).

## 3. From a table entry to an atom

For fixed $`\beta,\gamma`$ and a fixed chosen component, (10) now makes $`s_x`$ common to every anchor there. By (9) the three $`U`$ gaps of each such triple are

```math
s_x,\qquad s_x f(\gamma),\qquad s_x(f(\gamma)-1),
```

using coordinatewise operations. These vectors are translation invariant on the event that an anchor exists. Indeed they are actual gaps and any anchor gives the same values. List them over all these countably many choices.

Every actual pair carrying a listed gap is recurrent for $`S`$. To see this, take one listed value, measurable with respect to the $`U`$-invariant field, and the event in that field where it is listed. On the part of the event where the conditional displacement measure assigns it zero mass for a given compact $`V`$ window, almost surely no such pair occurs with first $`U`$ position in the unit box and both $`V`$ positions in the window. This follows by conditioning, using bounded displacement windows and exhaustion if necessary. Translate the unit box by a countable cover of $`U`$ and exhaust $`V`$.

Finally the conditional displacement measures for the original point process agree on the extension and on the original space. Indeed take the averages of bounded observables of the process over a Følner sequence in $`U`$. Their limits in mean square are the same on both spaces, by the mean ergodic theorem. Use truncation and countably many determining tests of the displacement measures on bounded windows. Hence recurrence holds for the original process. This proves Theorem 1.
