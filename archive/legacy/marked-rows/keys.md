# Repeated residues modulo the speed times the mark

[Main results and proof index](README.md)

We prove the main counting step for [Theorem 3](README.md#2-partial-specification-of-the-other-coefficients). Only (1), (2), (5), and criticality are used here. Assume

```math
w>h-t. \tag{11}
```

We use the hypotheses on uniform exponents, in particular $`[T]=\tau`$. On full restrictions impose [the preparation](symmetry.md#1-preparation), including (9), fixed signs and fixed limiting exponents of $`U,W`$ separately. Put $`Q=xT`$.

## 1. Keys

For a setting $`(x,y,U,W,T)`$ use the key

```math
\left(x,T,d,\frac{U y}{W/d}\bmod Q/d\right),\qquad d=(W,Q).
```

The denominator is invertible modulo $`Q/d`$ and $`d`$ is subpower by (9). Let $`m`$ count the distinct settings of any one key. Over the keys,

```math
\sum m(m-1)\le N^{2+t+o(1)} \tag{12}
```

for the full restrictions being considered. Indeed two settings in one key satisfy

```math
U_1W_2y_1-U_2W_1y_2=k x,\qquad T\mid k. \tag{13}
```

When the labels $`y_1,y_2`$ are different, their reduced ratio has height exponent $`\mu>t`$. Thus $`k\ne0`$ and $`|k|\le N^{t+o(1)}`$. The [raw count](../raw-relations/README.md#1-statements) gives the bound in (12), since (13) recovers $`T`$ and all four factors up to subpowers.

For equal labels, the ratio $`U_1/W_1=U_2/W_2`$ is forced since $`x/(x,y_1)`$ exceeds both products in (13). A given first setting therefore gives at most subpower choices of the second, by $`(U_i,W_i)`$ subpower in (9). This contribution to (12) is at most $`N^{2+h-w+o(1)}`$ by the degree hypothesis, strictly smaller in exponent than $`2+t`$ by (11).

## 2. Specified factors

Among full restrictions maximize $`s=[FG]`$ over assignments of positive factors

```math
|b|=U F R,\qquad |c|= W G S
```

with $`F,G`$ specified by the setting. This means that each belongs to a list of subpower size determined by $`(x,y,U,W,T)`$. The maximum exists by [diagonal selection](../raw-walks/prepare.md#1-restrictions). Indeed in a sequence approaching the supremum one may take one sufficiently late instance from each, with the count losses and list exponents tending to zero. Keep one choice of $`F,G`$ per setting by choosing a most frequent pair there.

Fix limiting exponents of the new factors, regularize the settings and take a common dyadic range for the key multiplicity $`m`$, keeping entire keys on a full restriction. The original degree exponent $`w`$ persists. Write $`[m]=l`$ and put

```math
\beta=[RS]=2h-t-s<\mu-1.
```

Here $`\beta>0`$, for the setting and $`R,S`$ determine $`z`$ up to subpowers. Indeed $`c z\equiv-b y\bmod x`$ and $`(c,x)`$ is subpower by (9), while $`[z]=[x]`$. The setting has positive degree exponent by (11).

At each setting take ordered pairs of different records, of total count exponent $`2+h+w`$. On retaining this exponent we may require

```math
(R_1,R_2),(S_1,S_2)\le N^{o(1)}.
```

For if the first gcd were at least $`N^\epsilon`$ for a fixed positive $`\epsilon`$ on a set retaining this exponent, at each setting take a first record having the most such partners. This leaves $`N^{2+h+o(1)}`$ second records. At each such record the gcd is specified by the list of divisors of the chosen $`R_1`$ there, contradicting maximality of $`s`$. The argument also works for $`S`$. Let the tolerance tend slowly to zero.

## 3. The projection

Use [the elimination in (10)](symmetry.md#2-the-projection) with $`U F,W G`$ in place of $`U,W`$, so $`g=(WG,Q)`$ is still subpower. We have

```math
P_1 z_1-P_2 z_2=k'x,\qquad T\mid k',
  \qquad P_i=g S_i R_{3-i}. \tag{14}
```

The coefficients $`P_i`$ have exponent $`\beta`$ and subpower gcd by §2 and (9). The labels $`z_i`$ differ and $`k'\ne0`$ by $`\beta<\mu`$. In particular (14) again determines $`T`$ and $`R_i,S_i`$ up to subpowers. Guess $`F,G`$ at cost $`N^{s+o(1)}`$ and $`d\mid Q`$ at subpower cost. From

```math
F R_1\,\frac{U y}{W/d}
\equiv \pm d G S_1 z_1 \pmod{Q/d}
```

we recover the key up to subpowers, since $`(F R_1,Q)`$ is subpower by (9). This leaves $`N^{l+o(1)}`$ choices for the setting, which fixes the rest of both records.

Thus the exponent of the number of distinct records (14) is at least

```math
2+h+w-s-l. \tag{15}
```

The upper bound for this exponent is $`2+\beta`$. If $`\beta\le1`$ this follows from the raw count since $`|k'|\le N^{\beta+o(1)}`$. Otherwise, at each fixed label triple $`x,z_1,z_2`$, different ratios $`P_1/P_2`$ have separation at least $`N^{\mu-2\beta-o(1)}`$, by their cross determinant and $`(x,z_1)`$ subpower. The ratios lie in an interval of length $`N^{o(1)}`$ and have subpower multiplicity. Thus the upper exponent is at most $`3+(2\beta-\mu)_+<2+\beta`$ in this case.

Comparing with (15) gives

```math
l\ge w-h+t>0.
```

Since the settings number $`N^{2+h-w+o(1)}`$, (12) implies equality. In particular the strict branch $`\beta>1`$ cannot hold.

We have proved that on a full restriction the settings have equal key multiplicity exponent

```math
l=w-h+t,
```

and the ordered pairs of settings with the same key and **different** labels give $`N^{2+t+o(1)}`$ records (13). This last assertion uses the bound for equal labels in §1 and the reversal of (13) by factoring. The multiplicity conclusion allows us to force another divisor in those records.
