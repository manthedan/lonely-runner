# Hidden observations and a bounded form

[Results](README.md) · [Scaling](scaling.md)

## 1. Location tests

Work in the [setting of the results](README.md#1-setting). For each finite set of places $`A`$ including infinity, the list $`J_A`$ of [possible users](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) is invariant under translations and positive rational dilations. The hidden marginal $`\mu_A`$ is unchanged up to translation and the simultaneous rescaling when restricting to any finite residue class with modulus supported outside $`J_A`$. Indeed the residue at each such prime is independent of these locations within the component, also after previous restrictions. In particular the whole list of residues away from $`J_A`$ is independent of $`Y_A`$ under $`\mu`$. Write $`\lambda\in K=\widehat{\mathbb Z}`$ for the finite label at the point.

Fix a finite set of primes $`E`$. Condition for now on $`J_A\subseteq E`$ if this has positive probability, or on any further event invariant for all translations and positive rational dilations. Use $`c`$ for the component rate of the coset. It is unchanged under all these operations. All the calculations can also be made by restricting the law without normalizing.

Use the product window

```math
W=\rho K_\infty\times\prod_{\ell\in A,\ \ell<\infty}K_\ell
```

with $`\rho>0`$. In the component use the unit vectors $`v_y=1_{y_A+W}/\sqrt{|W|}`$ in $`L^2`$ of the indicated coordinates, using any Haar volume there. Write $`k(y,z)=\langle v_y,v_z\rangle`$. This depends only on the marginal, up to coordinate change, and the difference at these places.
Let $`\psi`$ on $`K`$ use finitely many residue levels away from $`E`$ and be radial, meaning invariant under multiplication by profinite units. Given two such functions $`\psi,\phi`$ and a bounded compactly supported real-gap test $`g`$, we have

```math
\begin{split}
&\mathbb E\!\sum_{i\ne j,\ s_i\in[0,1)}
g(s_j-s_i) k(y_i,y_j)\psi(\lambda_i)\overline{\phi(\lambda_j)}\\
&\qquad=\int g\,ds\int\psi\,d\lambda\,
\overline{\int\phi\,d\lambda}\ \mathbb E\!\left[c^2\iint k\,d\mu\,d\mu\right].
\end{split} \tag{4}
```

Here the points are in the chosen coset and the ordinary finite cell. The notation $`d\lambda`$ denotes Haar probability on $`K`$.

For the proof, average the two label factors over common translations in $`K`$. This leaves the law unchanged and yields a function of the label difference invariant under units. The argument for [the hidden pair law](../tight-erosion/pairs.md#2-finite-sets-of-places) now applies. We include the details of the weights. The weighted displacement density is bounded by domination by all pairs and the bounded tests, allowing the fixed conditioning. Insert the sum of indicators of agreement at primes through $`P`$ divided by $`\sum_{p\le P}1/p`$. It tends to one in mean square on each bounded gap interval by product factorial intensity before restriction. Outside $`E`$ and the primes in the tests, the averaged label weight is unchanged by projection at an agreement prime. So is the kernel $`k`$ by the transport of $`\mu_A`$.
Thus as in the cited proof the density $`F(s)`$ equals the weak limit of the averages of $`F(s/p)`$ with weights proportional to $`1/p`$. The [real rescaling argument](../phase-maps/local.md#1-removing-a-divisibility-weight) makes it constant on each open half-line. Long real windows identify the constants by the ergodic theorem as in [determining the constants](../tight-erosion/pairs.md#3-determining-the-constants). Indeed independent locations in the component give independent uniform labels at the tested levels, independent also of their projected locations in $`A`$. The averaging of the label weight has the same integral as the original weight on two such draws. The convergence holds in mean by domination by the squares of the normalized total counts, uniformly integrable by the original pair law. These arguments prove (4) for the ordered full extension since the ordering and all the conditioning here commute with projections.

## 2. Character coefficients

The hidden character $`\theta_w`$ has real row $`w-\xi_w L`$ in the quotient and finite rows $`-w`$ with the [phase conventions](../prime-layers/short.md#2-a-count-in-a-time-interval). In an ergodic phase lift of the component, with phase $`\Phi`$, we have

```math
\chi_w(\Phi)=e(\xi_w s_i)\theta_w(y_i),
  \qquad e(t)=\exp(2\pi i t).
```

For distinct $`w`$ the characters are orthogonal since their real frequencies are distinct. Put

```math
b_w(\psi)=c\int v_y\overline{\theta_w(y)}
\psi(\lambda)\,d\mu(y). \tag{5}
```

Here the label is a function of the location. Products of these vectors paired at one row are unchanged by the choice of hidden origins and Hilbert coordinates.
Consider finite sums of tests $`f(\xi,\lambda)=\sum_i\widehat g_i(\xi)\psi_i(\lambda)`$ with smooth compactly supported $`g_i`$ on the real line, using the negative Fourier sign. With positive real frequency as output we claim

```math
\mathbb E\!\sum_{\xi_w>0}\|b_w(f(\xi_w,\cdot))\|^2
  \le \mathbb E[c] \int_{\mathbb R\times K}|f|^2.
\tag{6}
```

Indeed form the vector sum over the points of

```math
v_y\sum_i g_i(s)\psi_i(\lambda),
```

centered by its component expectation. The expected squared norm equals the right side of (6). The diagonal gives that quantity by the single intensity and Plancherel. By stationarity and (4) the off-diagonal cancels the squared expectation in components, since $`Y_A`$ and the tested labels are independent there. Within the component the correlation with the character at $`w`$ is exactly (5) applied to $`f(\xi_w,\cdot)`$ by single intensity. Thus (6) follows by Bessel's inequality.

For any fixed $`\psi`$ the expectation of squared norms on the left weighted by $`|\widehat g(\xi_w)|^2`$ defines integration against a locally finite measure in $`\xi>0`$. Local finiteness follows by using a transform nonzero on a prescribed compact interval. By (6) this measure is bounded by $`\mathbb E[c]\|\psi\|_2^2`$ times Lebesgue measure. To see the extension to general tests first approximate a smooth compact frequency test by transforms of smooth compact time tests, uniformly and in $`L^2`$ by cutting off the inverse transform. Use Fatou, then regularity.
This proves (6) for simple frequency tests supported on the positive half-line, using disjoint sets and one label test on each. Its right side then uses only positive frequencies. Equivalently the left side and any version with a measurable weight in $`[0,1]`$ on the rows give bounded quadratic forms on the radial $`L^2`$ space in positive frequency and the coordinates of $`K`$ outside $`E`$. We use the displayed formula first on the finite sums just indicated, which are dense.
