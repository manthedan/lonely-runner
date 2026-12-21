# Uniform spectral spread

[Main results and proof index](README.md)

Recall the [sampling law](sampling.md) with its failure probability $`\alpha<.093`$, and the conditional law $`\nu`$ of the selected denominator $`q'`$ on success. Use probability Haar measure on $`\mathcal G=(\mathbb R/2\mathbb Z)\times G`$. For a measure $`\nu`$ write $`\widehat\nu(\varphi)=\int\overline{\varphi(v)}\,d\nu(v)`$.

For every character $`\varphi(x,a)=e^{\pi i kx}\chi(a)`$ with $`\chi`$ neither trivial nor parity,

```math
1-|\widehat\nu(\varphi)|^2\ge .028. \tag{3}
```

Fix any target phase. For a phase at angular displacement $`t`$ from the target in turns, use the truncated loss

```math
D(t)=\min(.1,1-\cos(2\pi t)).
```

Here a conductor on the profinite part is the least positive modulus through which the character factors. We show that the expected loss at $`\varphi(q')`$ **before** conditioning on success is at least $`.02248`$, allowing arbitrary choice between the two candidates after $`H`$ has been drawn. Removing failures and centering at the mean direction will then give

```math
1-|\widehat\nu(\varphi)|\ge
  \frac{.02248-.1\alpha}{1-\alpha}
  \ge\frac{.02248-.0093}{.907},
```

which implies (3).

## 1. Large components

First suppose that $`\chi`$ is nontrivial on $`K`$, or has a prime-power component of conductor $`n=p^a>4`$ with $`n\ne5`$. We show that with probability at least $`1/3`$ neither candidate lies in the open arc of length $`1/7`$ centered at the target.
Condition on $`h,H,d`$ and the other components of $`q`$. On $`K`$ the phase from $`q`$ is uniform since the dual is torsion free. For $`a\ge2`$, even fixing $`q\bmod p`$ leaves a uniform phase on a rotation of $`b=n/p\ge3`$ equally spaced roots. The arc sees at most $`\lceil b/7\rceil\le b/3`$ of them. For $`n=p\ge7`$, there are at least $`p-3`$ equiprobable residues and the arc sees at most $`\lceil p/7\rceil\le(p-3)/3`$ of them, checking $`7`$ directly. Apply the union bound over the two shifts. This suffices since outside the arc $`D\ge4/49`$ by $`1-\cos(\pi t)\ge4t^2`$ for $`0\le t\le1/2`$.

## 2. The factor five

We next allow a conductor divisible by five and dividing sixty. Fix the real coordinates, the components of $`h`$ away from five and $`q`$ modulo twelve. These $`q`$ residues are uniform on units independently of $`h,H`$, since $`3\mid h`$. Thus the original law at five is unchanged. For $`j=2,4,8`$ there is at most one residue $`r_j\bmod5`$ of $`q-jh`$ that can put the phase in the arc of length $`1/7`$. These residues are determined before knowing $`h\bmod5`$ or which branch is taken. Allow arbitrary residues if none works.

One third of the $`h`$ are zero modulo five under the sampling law. Here $`q`$ is uniform on the four units and the two shifts miss the arc together with probability at least one half. Otherwise $`h`$ is uniform on the four units. Given $`h,H`$, the residue of $`q`$ is then uniform on $`H,3H`$ modulo five. The output residues of $`q-2H,q-4H`$ on those two rows are

```math
(-H,2H),\qquad(H,-H).
```

For $`H=h`$ to offer an arc hit on **both** rows one must have

```math
(r_2,r_4)=(-h,-h)\ \text{or}\ (h,2h).
```

This allows at most one unit $`h`$, since the first alternative has equal entries and the second does not. Likewise the branch $`H=2h`$ permits at most one unit $`h`$, using $`(r_4,r_8)`$ with $`2h`$ in place of $`h`$. On at least half the unit choices, either branch therefore misses with probability at least one half. Altogether both candidates miss with probability at least $`1/3`$, as required.

## 3. Conductors three, four, six and twelve

Write $`\|u\|`$ for distance to the nearest integer, and set

```math
w(a)=4\min(1/9,a)^2\quad(a\ge0).
```

Suppose equiprobable rows offer phases such that any choice on the first and any choice on the second are at distance at least $`a`$ in turns. Their average loss is at least $`w(a)`$. Indeed one truncated term alone gives $`.05>4/81`$ after averaging. In the untruncated case the average is at least $`1-\cos(\pi a)\ge4a^2`$ by the length of the midpoint of the two unit vectors.

Put $`t=kx`$. At conductor three or six pair the two possible values of $`q\bmod3`$. The initial phases differ by one third, while the two available shifts differ in turns by $`t`$ or $`2t`$ according to the branch, since $`3\mid H`$. Conditional on $`h,H,d`$, the branch is fixed and the rows remain equiprobable. Thus average loss is at least

```math
L_3(t)=w\left(\min\left(\left|1/3-\|t\|\right|,
  \left|1/3-\|2t\|\right|\right)\right).
```

At conductor four or twelve, fix $`q\bmod3`$ and pair its two odd residues modulo four. Initial phases are antipodal. The shift difference is $`2t`$ if $`H=2h`$, or $`t+\mathbf1_{h\ {\mathrm{odd}}}/2`$ if $`H=h`$. The original $`h`$ has unbiased parity. Thus averaging also over it gives at least

```math
L_4(t)=\tfrac12 w(\min(1/2-\|t\|,1/2-\|2t\|))
  +\tfrac12 w(\min(\|t\|,1/2-\|2t\|)).
```

For either function the average on every initial interval $`(0,T)`$ is at least $`9/400=.0225`$. The [arithmetic checker](check_gap.py) also verifies the following elementary calculation.

* $`L_4`$ has period $`1/2`$. On $`[0,1/9]`$ it equals $`2/81+2t^2`$, on $`[1/9,7/36]`$ it equals $`4/81`$, and on $`[11/36,1/2]`$ it is at least $`2/81`$. The integral up to $`7/36`$ already exceeds $`(9/400)(11/36)`$, so the omitted interval causes no problem.
* $`L_3`$ has period one and is symmetric about $`1/2`$. On $`[0,2/9]`$ it equals $`w(|1/3-2t|)`$ and on $`[2/9,1/2]`$ it equals $`w(|1/3-t|)`$. For

```math
I(z)=\int_0^z (L_3(t)-9/400)\,dt,
```

the only possible interior minima on $`[0,1]`$ occur when the argument of $`w`$ crosses $`3/40`$ upwards. The values, by integrating the capped quadratics, are

```math
\begin{array}{c|rrrrr}
  z&49/240&49/120&89/120&209/240&1\\\hline
  34992000 I(z)&73097&18194&75754&60217&172680
\end{array}
```

and hence all positive.

Both functions are even and also meet this bound at zero. Thus the same lower bound holds averaging at $`t=kx`$ on $`0<x<\delta`$ for every integer $`k`$. Removing $`0<x\le2c`$ costs at most $`(2c/\delta)4/81<.00002`$. This finishes the proof of (3).
