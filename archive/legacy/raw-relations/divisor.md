# An interval with no divisor

[Main results and proof index](README.md)

Assume $`e>0`$ is maximal and $`h`$ minimal for this $`e`$, as in [the projection with one coefficient fixed](rows.md). Use a primitive family of this excess and height. By (7) the three coefficients have exponent $`h`$. We may take any orientation with

```math
d=(b,c),\quad D=[d],\quad Q=x/d,\quad B=b/d,\quad C=c/d,\quad
u=h-D.
```

Indeed $`d\mid x`$ by primitivity, and

```math
B y+C z\equiv0\pmod Q,\qquad (B,C)=1,\quad
(BC,Q)\le N^{o(1)}. \tag{8}
```

The last bound follows from (8) and (1) since $`(B,Q)\mid z`$ and $`(C,Q)\mid y`$.

**Lemma.** If $`T`$ is a positive divisor of $`|B|`$ with $`t=[T]<u`$, then

```math
2u-t>\mu-1. \tag{9}
```

The divisor may vary arbitrarily with each record. This applies after any restriction retaining the count exponent.

We have $`u>0`$, since otherwise at fixed $`x,y`$ there would be subpower choices for $`d,B,C`$, then at most $`N^{D+o(1)}`$ choices for $`z`$ by the congruence. This would contradict $`e>0`$ at $`h=D`$.

In particular $`T=1`$ in (9) gives $`2u>\mu-1`$. Omitting any positive-exponent factor of $`|B|`$ gives

```math
S\mid |B|,\quad [S]>0
  \quad\Longrightarrow\quad [S]>\mu-1-u\ge\mu-2. \tag{10}
```

The assertion also holds for $`|C|`$ by interchange.

The proof uses the pairing of [modular slopes](../smooth-slopes/pairing.md) with one assigned divisor. Here a collision of the residues used in the proof is itself a record of strictly lower height. We give the argument in full.

## 1. Cost of recovering a residue

Suppose (9) fails. Group the records by the setting

```math
(x,d,y,T),\qquad
\text{and use the key}\quad K=(x,d,T y\bmod Q).
```

For any collection of distinct such settings, write $`m(K)`$ for the multiplicities of the keys. We have a strict saving

```math
\sum_K m(K)^2 \le N^{2+t+D+e-\eta} \tag{11}
```

for some $`\eta>0`$ along the sequence.

Indeed equal-label pairs at a key are identical, because $`Q/(Q,y)`$ has exponent $`\mu-D>t`$. The diagonal costs at most $`N^{2+t+o(1)}`$ since $`d\mid x`$. For a pair with $`y_1\ne y_2`$ we have

```math
d T_1 y_1-d T_2 y_2=a' x.
```

Here $`a'`$ is a nonzero integer by the pair height from (1). This is a record of height exponent $`D+t<h`$ and it determines the pair up to subpowers since $`d\mid x`$.

By minimality of $`h`$ these smaller records have a strictly smaller excess, even after taking a further subsequence. This proves (11).

## 2. Removing specified factors

Take positive divisors

```math
F\mid |B|/T,\qquad E\mid |C|
```

specified by the setting, meaning given by lists of subpower size at that setting. On a further family with the same count exponent maximize $`s=[FE]`$ subject to this condition, allowing subsequences. Existence follows by the diagonal argument of [Rows §1](rows.md#1-maximal-excess), including the list losses among the exponent errors. Fix $`F,E`$ at each setting by retaining a most productive choice there. Write

```math
B=T F R,\qquad C=E S,\qquad
\beta=[R S]=2u-t-s.
```

Keep a dyadic range of the setting sizes carrying the full count exponent, writing $`N^{w+o(1)}`$ for those sizes. Then

```math
w\ge h+e-t>D.
```

Since at a setting $`R,S`$ leave at most $`N^{D+o(1)}`$ choices of $`z`$ by (8), it follows that $`\beta>0`$. By failure of (9),

```math
\beta\le\mu-1. \tag{12}
```

Compute key multiplicities among the surviving settings. Keep a dyadic range $`N^{l+o(1)}`$ of these multiplicities carrying the full count exponent. This retains entire keys. There are $`N^{2+h+e-w+o(1)}`$ remaining settings, so (11) gives

```math
2+h+e-w+l<2+t+D+e,\qquad l<w-u+t. \tag{13}
```

Form the $`N^{2+h+e+w+o(1)}`$ ordered pairs of different completions at a setting. We may retain this exponent and impose

```math
(R_1,R_2),(S_1,S_2)\le N^{o(1)}.
```

Otherwise for a fixed positive cutoff one gcd has at least that exponent on a family of pairs of the full exponent, along a subsequence. Choose at each setting a first completion with the most such second completions. As there are at most $`N^{w+o(1)}`$ possible first completions there, the chosen second completions have total count exponent $`2+h+e`$. The divisor list of the tested first residual gives a new specified factor of the tested second residual of positive exponent, contradicting the maximum of $`s`$. Thus we may let the cutoff decrease sufficiently slowly.

## 3. Projecting the pairs

Writing $`g=(E,Q)`$, we have

```math
P_1 z_1\equiv P_2 z_2\pmod Q,\qquad
P_1=g S_1 R_2,\qquad P_2=g S_2 R_1. \tag{14}
```

Indeed multiply the two congruences (8) by $`R_2,R_1`$ and eliminate $`y`$. The factor $`g`$ restores the modulus after dividing out $`E`$ and is subpower by (8). The $`P_i`$ have exponent $`\beta`$, subpower common gcd and subpower gcd with $`Q`$.

A tuple $`x,d,z_1,z_2,P_1,P_2`$ determines its original ordered pair of records up to $`N^{s+l+o(1)}`$ choices. Guess $`g`$ and recover $`R_i,S_i`$ by factorization, at subpower cost. Guess $`F,E`$ at cost $`N^{s+o(1)}`$. Now

```math
F R_1(T y)\equiv -E S_1 z_1\pmod Q
```

determines the key up to subpower choices, since $`(F R_1,Q)`$ is subpower. The setting costs $`N^{l+o(1)}`$ choices, and the remaining data follow from the two triples.

Hence the count exponent of the tuples is at least

```math
2+h+e+w-s-l>2+D+\beta+e \tag{15}
```

by (13).

If $`D+\beta\le1`$, multiply (14) by $`d`$ to obtain a record

```math
d P_1 z_1-d P_2 z_2=a'' x
```

at height exponent $`D+\beta`$. We have $`z_1\ne z_2`$ by primitive uniqueness at a triple, and $`a''\ne0`$ by the height of that pair. Again $`d\mid x`$ costs only subpowers in reversing the map. This contradicts maximality of $`e`$ by (15).

For $`D+\beta>1`$, at fixed $`x,d,z_1,z_2`$ any two possible slopes $`P_1/P_2`$ have cross determinant divisible by $`Q/(Q,z_1)`$ by (14). Distinct slopes are separated by at least $`N^{\mu-D-2\beta-o(1)}`$ inside an interval of length $`N^{o(1)}`$, and each has subpower multiplicity by the common gcd bound. Thus the tuple count exponent is at most

```math
3+(2\beta-\mu+D)_+.
```

This is at most $`2+D+\beta`$ by (12) and $`D+\beta>1`$, again contradicting (15). This proves the lemma.
