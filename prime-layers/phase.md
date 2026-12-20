# The conditional law of the phase

[Results](README.md) · [Change of primes](change.md)

## 1. Conditioning and transport

Use the pair measure $`\nu`$ of [§1 of the change of primes](change.md#1-pair-measure). Write $`z`$ for its retained data consisting of the real component $`\omega`$ of the full process, the first label $`j`$, the displacement $`h`$ and any retained ordinary extra marks. In the component use the lattice phase $`\Phi`$ of the coset, evaluated at the real origin. At a first point of time $`t`$ take the phase at that time,

```math
\Phi_t=\Phi-(tu,0).
```

This has no shift of the finite origin. Disintegrate the measure carrying $`\Phi_t`$ over the data $`z`$ to obtain conditional probability laws $`\nu_z`$. Real stationarity makes the measurement per unit time independent of the root interval used.

Take the joint measure of the process and the phase in a measurable choice of ergodic lift, as in [the hidden position argument](../prime-hidden/coordinates.md#2-stationary-coordinates). For two such lifts use an ergodic joining over the process. The projections to both lifts have their prescribed laws and the common hidden translation of the locations is constant on the joining. Consequently the joint laws of the phase and the entire process differ by just this translation. No determination of the phase by the observed configuration is needed. This is why the law $`\nu_z`$ is specified up to a component-dependent translation.

For fixed $`p,q,j_0,b`$ the transformation (9) is invertible on the full process and pushes components to components. The phase changes by

```math
\Phi'_{qt/p}=(q/p)\Phi_t+c_\omega \tag{13}
```

in joint law, with a constant in the target solenoid depending on the component and the fixed transformation. To see this, first lift to the intermediate process of [the change of primes](change.md#2-the-intermediate-component), and apply the two residue projections to that lift. They divide the phase by $`q`$ and $`p`$ respectively since the lattice is rational. Their ergodic lifts can be identified with the chosen ones up to translations as just explained. An integer translation of the finite labels does not alter the hidden positions. Subtracting the respective time phases gives (13).

The data $`z`$ transform bijectively on the two pieces with the prescribed root residues and divisibility of the finite displacement. This uses the full component and the extra marks, which we leave unchanged under (9). Hence $`\nu_{z'}`$ is the image of $`\nu_z`$ under (13) almost everywhere on these pieces. This conclusion holds simultaneously for the countably many changes. Equivalently one can disintegrate over the unweighted component law first, counting actual pairs in each real component, and then apply the joint-law identity in each component. The weight of a component in the pair measure is absolutely continuous with respect to that unweighted law on bounded windows.

## 2. Finite coordinates

Use an integral basis of $`\Gamma`$ to choose phase representatives with real part in the half-open unit box and finite coordinates in $`K_f`$. In rational space write $`x_\infty,x_f`$ for these representatives. Decompose the finite marginal of $`\nu_z`$ into an absolutely continuous and a singular part for Haar measure on $`K_f`$. Split $`\nu_z`$ accordingly into $`\nu_z^a+\nu_z^s`$. Equivalently, restrict to the inverse image of a Haar-null support for the singular part and take the complement. These are measurable kernels by ordinary disintegration and Lebesgue decomposition, also obtained using densities relative to the sum of the marginal and Haar law on the product with $`z`$.

Both parts are carried separately under (13). Indeed to put a new representative back in its box one adds some element of the countable diagonal rational group. The finite map therefore uses countably many possible affine changes with invertible linear part, preserving Haar-null sets in both directions. This also proves independence of the split from the basis and origins.

For a rational row $`d`$ let

```math
F_z(d)=\left|\int\chi_d\,d\nu_z^a\right|.
```

For fixed $`B\ge1`$ we have at almost every $`z`$

```math
\sup_{\substack{\|d\|_*\le B\\ n!d\notin\Gamma^*}}
F_z(d)\longrightarrow0\qquad(n\to\infty). \tag{14}
```

Indeed the real part of the character, meaning its factor $`e(d x_\infty)`$, ranges over a precompact family in uniform norm, since the real representative is bounded and the row is in a bounded set in this component. Use a finite net to a prescribed accuracy. For each member integrate it against the measure conditional on the finite coordinate, giving an $`L^1`$ density there after multiplication by the finite marginal density. Approximate these finitely many densities in $`L^1`$ by functions constant on cosets of $`n!K_f`$, which exhaust the Borel sets as $`n`$ grows. The resulting integrals against the finite character vanish if $`n!d\notin\Gamma^*`$. This proves (14), with no regularity required in the real representative.

## 3. Applying separation

Choose any measurable nonzero rational row $`d=d(z)`$, for example a fixed row in the chosen basis. Work on $`|s|\le R`$ for fixed $`R`$. With arbitrarily small loss of mass, including in the weighting (8), we may assume

```math
\|d\|_*\le B,\qquad m d\in\Gamma^*
```

for fixed large $`B`$ and fixed positive integer $`m`$, by taking the latter a sufficiently large factorial. Under (13), for $`d'=(p/q)d`$,

```math
F_z(d)=F_{z'}(d').
```

By (11), $`\|d'\|_*'\le 2B`$ except for vanishing weighted mass. Indeed the real quotient body has scaled by $`q/p`$ while $`u`$ is unchanged. For each fixed $`n`$ the weighted mass where $`n!d'\in(\Gamma')^*`$ tends to zero. Otherwise apply [Lemma 3](change.md#3-separation) to the rows $`m n!d`$ and $`m n!d'`$ with bound $`2Bm n!`$.

Consequently (14) in the target and target marginal control give convergence of $`F_z(d)`$ to zero in weighted measure. Explicitly, first take $`B,m`$ for the desired source accuracy. For any fixed positive tolerance take $`n`$ large so that the target supremum in (14) with $`2B`$ exceeds the tolerance on arbitrarily small mass in $`|s'|\le2R`$. Then let $`J\to\infty`$ in the prime sampling. The weighted mass of every fixed source event tends to its original mass by (8), so $`F_z(d)=0`$ almost everywhere. Exhaust all rational rows and windows. Character uniqueness on the solenoid gives

```math
\nu_z^a=\nu_z^a(1)\,m_{\mathrm{Haar}}.
```

This proves the theorem.

## 4. A Fourier form without any density assumption

For the whole measure write $`C_z(d)=|\int\chi_d\,d\nu_z|`$. Put

```math
L_z=\sup_{B\ge1}\lim_{n\to\infty}
  \sup_{\substack{\|d\|_*\le B\\n!d\notin\Gamma^*}} C_z(d).
```

Then almost everywhere

```math
L_z=\sup_{d\ne0}C_z(d). \tag{15}
```

Indeed $`L_z`$ is unchanged in (13). The rows under consideration stay bounded in real norm and escape every fixed multiple of the integer dual lattice in the sense of unbounded denominators tending to infinity. This property is unchanged by a fixed rational multiplication, since any two rational lattices are commensurable. Thus the proof in §3 applies to $`(C_z(d)-L_z)_+`$ directly, since the corresponding assertion (14) holds by definition for that function.
