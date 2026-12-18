# Counting returns at all heights

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#1-results) using [the small box argument](../return-rank/sampling.md), with a different way to use the collisions of translates.

## 1. Individual denominators on a common sublist

Fix $`0<\epsilon<.009`$ and put $`\beta=b-\epsilon`$. There are a fixed positive integer $`D`$, constants $`c_0>0`$, $`0<\delta\le1/4`$, and a common sublist

```math
q=G/\gcd(G,D),\qquad
W=\{v\in V:q\mid v,\ v\le DB\},\qquad u_v=v/q
```

with the following properties for all large $`N`$.

* $`|W|\ge m_0`$ and more than $`(b-\epsilon/2)N`$ speeds in $`W`$ exceed $`c_0 B`$.
* The following implication holds simultaneously for all

```math
\sqrt{\log N}\le t\le\log N,\qquad
X=e^t,\qquad Q=\lfloor e^{\delta\sqrt t}\rfloor.
```

For any $`v_1\in W`$ put $`m_1=v_1/q`$. If $`j`$ is an integer such that for all but at most $`(b-\epsilon/2)N`$ speeds of $`W`$,

```math
\|h_v j u_v/m_1\|\le1/(NX)
  \quad\text{for some }1\le h_v\le Q, \tag{6}
```

with $`h_v`$ integral, then

```math
\operatorname{den}(j/m_1)\le Q^{3/\epsilon}.
\tag{7}
```

To prove both assertions by contradiction take failures with $`D=i!`$, $`c_0=1/i`$, $`\delta=1/i`$, $`i\to\infty`$ and $`N`$ arbitrarily large so that $`Q\ge D^2`$ throughout the indicated range and $`\sqrt i\log\log N=o((\log N)^{1/4})`$ along the sequence. The simultaneous restrictions used in [the transfer](transfer.md#3-the-lift-and-the-denominator) give $`p_N(W)\to0`$ since at most $`N-m_0\le bN`$ speeds fail each initial test before relaxation. In particular $`|W|\ge m_0`$. If at most $`(b-\epsilon/2)N`$ of these speeds exceed $`B/i`$, apply the speed cutoff once more to $`W`$ with relaxation $`\sqrt i`$. The resulting almost cover has at least $`m_0`$ speeds, all at most $`B/\sqrt i`$, contrary to the definition of $`B`$.

For a failure of the second assertion use [Theorem 1](README.md#1-results) on this sequence $`W`$ with $`\psi=j/v_1`$, using the smaller parameter $`X'=\exp(t/i)`$ in that theorem. Condition (6) gives the required approximations with denominator at most $`Q`$ and at most $`(b-\epsilon/2)N`$ failures. Indeed $`X'=N^{o(1)}`$, $`X'\to\infty`$ and $`\log(3Q)+\log\log N=o(\sqrt{\log X'})`$ by the choices of $`N,\delta`$. The corresponding parameters of $`W`$ satisfy $`B_W\ge B`$, $`G_W\le G`$, and $`q\mid G_W`$. Indeed adjoining $`q`$ to any divisor by taking the lcm preserves its multiples in $`W`$. Obtain a rational $`r`$ with

```math
|\psi-r|\le1/(BN(X')^{1/2}),\qquad
\operatorname{den}(G_W r)\ll Q^{2/\epsilon}.
```

Thus $`\operatorname{den}(q r)\ll D Q^{2/\epsilon}`$ since $`G_W/q\le D`$. Now

```math
m_1\operatorname{den}(q r)\,|j/m_1-q r|
  \le \frac{D\,\operatorname{den}(q r)}{N (X')^{1/2}}<1.
```

The left side is integral, so $`j/m_1=q r`$, giving (7) and a contradiction. This proves the assertions with fixed constants.

## 2. Testing an additional speed

Take $`v_1\in W`$ with $`v_1\ge c_0B`$ and use $`m_1=v_1/q`$. For $`S\subseteq W`$ and $`z>0`$ set

```math
P_S(z)=\{j\bmod m_1:\ \|j u_v/m_1\|\le z\quad (v\in S)\}.
```

For every fixed $`0<\xi\le1/2`$ there is a fixed integer $`d`$ such that uniformly for $`0<r\le R\le N^{-\xi/2}`$,

```math
|P_S(R)|\le(1+2R/r)^d |P_S(r)|. \tag{8}
```

Indeed $`m_1\le D^2 B/G\le D^2 N^{C_0}`$ by [the polynomial bound on the normalized height](../return-rank/lattice.md#1-a-common-cutoff), valid in both settings. Apply [the residual vector proof](../return-rank/sampling.md#1-small-boxes-in-a-cyclic-group) with any fixed $`d>2C_0/\xi`$. Each $`d`$-rowed minor of the signed residuals has denominator dividing $`m_1`$ and size at most $`d!R^d`$, so vanishes for large $`N`$. Packing in the real span gives (8).

For any $`t`$ from §1 set $`a=1/(2NX)`$ and call $`w\in W`$ effective for $`S`$ if

```math
|P_{S\cup\{w\}}(a)|\le \frac{5^d}{Q+1}|P_S(a)|.
```

We claim that more than $`(b-\epsilon/2)N`$ speeds are effective whenever

```math
|P_S(a)|>(1+2Q)^d Q^{7/\epsilon}. \tag{9}
```

For any $`j\in P_S(a/Q)`$ and any ineffective $`w`$ consider the $`Q+1`$ translates

```math
P_{S\cup\{w\}}(a)+l j,\qquad 0\le l\le Q.
```

They lie in $`P_S(2a)`$ of size at most $`5^d|P_S(a)|`$. By ineffectiveness two translates intersect. Subtracting gives (6) at $`w`$ with $`h_w`$ the positive difference of the two indices. If there were at most $`(b-\epsilon/2)N`$ effective speeds, (7) would hold throughout $`P_S(a/Q)`$. Fractions modulo one of denominator at most $`Q^{3/\epsilon}`$ number at most $`Q^{7/\epsilon}`$ for large $`N`$. Applying (8) would contradict (9).

## 3. Covering by arcs

Take a maximal family of angles in $`\mathcal R_\rho(\beta)`$ modulo one separated by more than $`3\rho/(c_0B)`$. By §1 a fraction at least $`\epsilon/2`$ of the angles have one common speed $`v_1\in W`$ with $`v_1\ge c_0B`$ returning within $`\rho`$. Indeed each angle has at least $`(\epsilon/2)N`$ such speeds. Restrict to that fraction.

Use the same $`v_1,W,D,c_0,\delta`$ throughout. Start with $`S`$ empty and run §2 at successive values

```math
t_j=2^{-j}\log N,\quad j=0,1,\ldots,J,
```

where $`J`$ is maximal with $`t_J\ge\sqrt{\log N}`$. Use subscripts $`j`$ also on $`a,X,Q`$ for the corresponding parameters of that stage.

At stage $`j`$, while (9) holds with these parameters, each remaining angle has at least $`(\epsilon/2)N`$ effective speeds returning within $`\rho`$. Choose one effective speed doing so for at least an $`\epsilon/2`$ fraction of the remaining angles, retain those angles, and add the speed to $`S`$. Each step reduces the current cardinality $`|P_S(a_j)|`$ by a factor at least

```math
(Q_j+1)/5^d\ge\exp(\delta\sqrt{t_j}/2).
```

The cardinality stays positive, so (9) eventually fails. Keep $`S`$ and the surviving angles for the next stage.

At the start of each stage the logarithm of the current cardinality is $`O(t_j)`$. For $`j=0`$ this holds by $`m_1\le D^2 N^{C_0}`$. For $`j>0`$, the preceding stage ended with

```math
\log|P_S(a_{j-1})|\le O(\sqrt{t_{j-1}}).
```

Increasing the radius from $`a_{j-1}`$ to $`a_j`$ costs at most

```math
d\log(1+2a_j/a_{j-1})=d\log(1+2e^{t_j})
```

in this logarithm by (8). This proves the assertion, including if some stages have no steps. Thus stage $`j`$ uses $`O(\sqrt{t_j})`$ tests. Their total over all stages is $`O(\sqrt{\log N})`$ by geometric summation.

At the end of the last stage each surviving angle $`\theta`$ gives

```math
j'=\operatorname{round}(v_1\theta)\bmod m_1
\ \in P_S((1+D/c_0)\rho)
```

by the triangle inequality. Each $`j'`$ leaves at most $`q`$ residues for the rounded integer modulo $`v_1`$, hence at most $`q`$ angles by separation. By (8) and the failure of (9) at stage $`J`$ the number of surviving angles is at most

```math
q(1+2Q_J)^d Q_J^{7/\epsilon}
\big(3+2(1+D/c_0)\rho/a_J\big)^d.
```

The upper radius in (8) is admissible since $`\rho\le N^{-\xi}`$. Restore the discarded fractions and use $`t_J<2\sqrt{\log N}`$ to absorb $`X_J^d`$ and powers of $`Q_J`$. This gives

```math
G (1+N\rho)^{O(1)}
\exp\big(O(\sqrt{\log N})\big)
```

angles in the original family. The arcs of radius $`3\rho/(c_0B)`$ around them cover by maximality.

For the lower bound all speeds of $`W`$ return within $`\rho`$ on the arcs of radius $`\rho/(DB)`$ around $`q^{-1}\mathbb Z`$. Since $`N-m_0\le\beta N`$ these arcs lie in $`\mathcal R_\rho(\beta)`$. They are disjoint for large $`N`$ since $`B/G\ge2m_0-N\ge N/50`$. Their measure over one period is at least $`2\rho G/(D^2B)`$. This completes the proof.
