# Pure spectral masses at every scale

[Theorems](README.md) · [Amplitudes](coefficients.md) · [The gap test](wiener.md)

## 1. A finite omission in the dilation theorem

Use the radial subspace of $`L^2((0,\infty)\times F,d\xi\,dy)`$ given by invariance under multiplication of $`y`$ by elements of $`K^\times`$. On it use the [operators $`R_q`$ of (4)](coefficients.md#4-the-linear-map). If a bounded operator on this subspace commutes with $`R_p`$ for all primes outside a fixed finite set, it commutes with all

```math
D_r f(\xi,y)=\sqrt r\, f(r\xi,y),\qquad r>0. \tag{5}
```

Indeed take the finite Fourier transform, meaning the transform on $`F`$ alone. It preserves the radial subspace. The operators $`R_q`$ then agree with the simultaneous rational dilations in [the radial spectral theorem](../dilation-groups/spectral.md#1-the-joint-spectral-coordinates). Its proof works with the fixed finite set omitted. More explicitly the missing radial factors are auxiliary Hilbert spaces, and the remaining phase coordinates are still independent given the real Mellin frequency, with the same moments $`p^{-|k|/2}`$ after subtracting the real phase. The [recovery argument](../dilation-groups/spectral.md#2-recovering-the-real-frequency) is unchanged if all prime sums omit that set. This changes the harmonic sum and the deterministic bounds for the scores by bounded amounts and one can still take the first cutoffs at which the remaining harmonic sum reaches $`2^{j^2}`$. Thus the real action is a bounded spectral function of the remaining commuting unitaries. This gives (5) also before the finite Fourier transform.

## 2. A projection that can enter a power of the amplitude

Write $`P`$ for averaging over finite translations by $`K`$ in $`L^2(M)`$. Put

```math
a(X,\xi)=a_\xi(K)=\int_K b_\xi(y)\,dy.
```

For $`P`$-invariant vectors $`v`$, meaning $`Pv=v`$, [the origin formula (3)](coefficients.md#3-a-bounded-amplitude-at-the-finite-origin) gives

```math
P(b v)=a v. \tag{6}
```

The averaging is with Haar probability. In particular $`a`$ itself is $`K`$-invariant.

Write $`P_m`$ for averaging just at the primes up to $`m`$, over the subgroup of $`K`$ with zero entries elsewhere. Then $`P_m\to P`$ strongly. For example these are the decreasing projections onto the invariant spaces of subgroups whose union is dense in $`K`$. The measurable action on $`L^2(M)`$ is strongly continuous. To see this on $`K`$, convolve vectors with continuous functions on $`K`$. The resulting vectors are continuous under translation in norm, and their linear span is dense. Otherwise a nonzero vector orthogonal to all of them would have zero matrix coefficients almost everywhere against every member of a countable dense family, impossible by unitarity. We used separability, which follows from the countable frequency lists and the standard process space.

The multiplication operator $`M_b`$ commutes with all $`W_q`$ by (3). The projection $`P_m`$ commutes with every $`W_p`$ for $`p>m`$, because each such $`p`$ acts by a unit at the averaging places. This property of the **finite** averages will allow the projection in (6) to be used even though full averaging over $`K`$ need not commute with a simultaneous dilation.

## 3. All moments

Fix any integer $`k\ge1`$. From the radial subspace to $`L^2(M)`$ take

```math
L_m=(P_m M_b)^{k-1} B
```

with $`B`$ restricted to the radial inputs. This is bounded and intertwines $`R_p`$ with $`W_p`$ for $`p>m`$. Consequently $`L_m^*L_m`$ commutes with those $`R_p`$, and hence with (5). For any radial input $`f`$,

```math
\|L_m D_r f\|_2^2=\|L_m f\|_2^2.
```

Take $`m\to\infty`$. The operators converge strongly to $`(P M_b)^{k-1}B`$ by the uniform bounds. At $`f(\xi,y)=g(\xi)1_K(y)`$ their limit is $`g(\xi)a^k`$ by (6). It follows for every $`r>0`$ that

```math
\int |g(\xi)|^2 |a|^{2k}\,dM
  =\int r |g(r\xi)|^2 |a|^{2k}\,dM. \tag{7}
```

In particular with $`g`$ the indicator of $`(0,1]`$, the expected sum of the $`k`$th powers of the unmarked spectral atom masses on $`(0,T]`$ equals $`T`$ times its value at $`T=1`$.


The atom masses are at most $`c^2`$ by (2), and (1) bounds their expected sum on $`(0,1]`$ by $`c`$. Thus moment uniqueness for finite measures on $`[0,c^2]`$ gives, for any nonnegative Borel function $`\Psi`$,

```math
\mathbb E\sum_{\xi\in I}
|a|^2\Psi(|a|^2)
  = |I|\int\Psi\,d\Lambda, \tag{8}
```

where the sum is over nonzero unmarked amplitudes, $`I\subset(0,\infty)`$ is bounded Borel and $`\Lambda`$ is the finite measure given by the sum on $`(0,1]`$ with each atom weighted by its mass. In particular the expected number of atoms above any fixed positive threshold is constant per unit frequency on the entire positive half-line. Atoms at negative frequencies are the reflections.

## 4. Several observations together

Suppose the product intensity hypotheses and all projection laws include extra marks. Use any fixed finite collection of bounded measurable functions of those marks as weights on the points. Denote their simultaneous amplitudes by $`a_1,\ldots,a_l`$, and write

```math
H=(a_i\overline{a_j})_{i,j=1}^l.
```

Use the union of the positive frequency lists for all weights and cells. These still transform in the same way since the weights stay on their points. For each weight use its own $`B_i,b_i`$ in (3) and (4). All are bounded as before, with the intensity constants increased as needed. For instance in (1) a weight replaces $`c`$ by its second moment integrated against the intensity measure on the marks.

Then (8) holds for $`H`$ with weight $`\operatorname{tr}H`$. Indeed allow finite linear combinations of words in $`P_m M_{b_i}`$ and $`P_m M_{\overline{b_i}}`$ applied to any $`B_j`$. The same proof gives (7) for the squared modulus of any polynomial of the form $`a_j Q(H)`$. Polarize against the polynomial $`a_j`$ and sum over $`j`$. This gives the claimed law first against every polynomial $`Q`$ in the entries, then in general by the boundedness of the entries and polynomial density, since conjugation just exchanges indices. The matrix is measurable in the real component by polarization of spectra, independently of the choice of phase on the sample.
