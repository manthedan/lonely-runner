# A single surviving vector

[Overview](README.md) · [Cyclic extensions](hecke.md)

For $`0\ne u\in\mathbb R^r`$, $`r\ge2`$, define the probability $`\mathcal H_u`$ on unimodular lattices having $`u`$ as a primitive vector. First take a Haar random lattice $`L`$ in $`u^\perp`$ of covolume $`1/\|u\|_2`$, using the invariant measure at that covolume. Choose a uniform homomorphism $`\theta:L\to\mathbb R/\mathbb Z`$ for Haar probability on the compact group of homomorphisms. Use the lattice

```math
\{y+t u:y\in L,\ t\in\mathbb R,\
t\bmod1=\theta(y)\}. \tag{1}
```

This parametrization by an orthogonal projection and a homomorphism is bijective. The law is invariant under the determinant-one stabilizer of $`u`$ by the base and fiber Haar properties, and $`\mathcal H_u=\mathcal H_{-u}`$.

**Lemma 2.** Let $`H`$ have covolume $`q`$ as [before](hecke.md), with $`q`$ prime tending to infinity. Assume it has a primitive vector $`u_q\to u\ne0`$ and its shortest vector outside $`\mathbb R u_q`$ tends to infinity in length. Then a uniform index-$`q`$ extension tends in law to $`\mathcal H_u`$.

Apply a real determinant-one map tending to the identity to arrange $`u_q=u`$. This is possible by completing the nearby vectors to nearby bases and adjusting one of the other rows for the determinant. The orthogonal projection $`H_0`$ of $`H`$ to $`u^\perp`$ has covolume $`q/\|u\|_2`$, and its minimum tends to infinity because any lift can be adjusted by $`u`$ to have bounded component on that axis.

Of the lines in $`H/qH`$, just one projects to zero in $`H_0/qH_0`$. Discard this event of probability tending to zero. The projection of the extended lattice then has a uniform index-$`q`$ extension law over $`H_0`$, since each projected line has exactly $`q`$ lifts. This extension $`L`$ converges to Haar at the stated covolume by [Lemma 1](hecke.md), after a fixed scalar change of size. The vector $`u`$ remains primitive. Indeed an added vector on its line would require the discarded choice.

For fixed $`L`$, write $`\theta_0`$ for the shift homomorphism of $`H`$ over $`H_0`$. The $`q`$ possible extensions give exactly the $`q`$ extensions of $`\theta_0`$ to $`L`$. To see this, each resulting lattice has the form (1), with shift extending $`\theta_0`$ and the $`q`$ lattices distinct. Conversely the choices of the shift at a generator modulo $`H_0`$ differ by multiples of $`1/q`$.


Thus the conditional mean of $`\exp(2\pi i\theta(y))`$ is zero at every $`y\in L\setminus H_0`$. On a compact subset of a local chart of the projected lattices choose continuous bases for $`L`$. Each fixed nontrivial Fourier mode on the torus of homomorphisms now corresponds to a nonzero bounded-length vector $`y\in L`$ on this compact set, so it has zero conditional mean for all sufficiently large $`q`$. By Fourier approximation and the projected convergence we get precisely the required Haar choice of homomorphism in the limit. For details, discard a set of arbitrarily small probability in the bases by tightness. Use finitely many charts with compactly supported continuous cutoffs on the base summing to one on the retained compact set. On each chart approximate a continuous bounded test times the cutoff by finite sums of continuous functions of the base times fixed Fourier modes. Only the constant terms contribute to the limit. The reconstruction (1) is continuous in these charts, proving the assertion.

## 1. A deterministic version for congruence sublattices

Fix a unimodular row lattice $`D\subset\mathbb R^r`$ and let $`D_p\subset D`$ have index $`p`$. Take primes $`p,q\to\infty`$ with $`q/p\to t>0`$ and put

```math
R_s=\operatorname{diag}(s,1,\ldots,1),\qquad
H=D_p R_{q/p}.
```

Then $`H`$ has covolume $`q`$. If no nonzero vector of $`D`$ belongs to $`D_p`$ infinitely often along the sequence, [Lemma 1](hecke.md) gives the Haar limit of uniform extensions. If a fixed primitive vector $`u\in D`$ belongs to each $`D_p`$ and all other fixed vectors outside its line belong only finitely often, Lemma 2 gives limit $`\mathcal H_{u R_t}`$. In each case the length conditions follow by discreteness of $`D`$ and uniform boundedness of the matrices and their inverses. These assertions apply along every subsequence satisfying the indicated conditions.
