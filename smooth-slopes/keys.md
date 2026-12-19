# Representations of one residue

[Main results and proof index](README.md)

Use (2) from [the statement](README.md#2-modular-slopes). We bound the cost of recovering a setting

```math
(x,d,y,u,v)
```

from one residue. Here $`u,v`$ are positive integers with fixed limiting exponents, $`u\mid b`$ and $`v\mid c`$ on some record using $`x,d,y`$. Write

```math
t=[uv]<A,\qquad t+D\le1.
```

We use an arbitrary set of distinct such settings. In particular we have $`(u,v),(uv,Q),(y,Q)\le N^{o(1)}`$. The key of a setting is

```math
\left(x,d,g,\frac{u y}{v/g}\bmod Q/g\right),\qquad g=(v,Q). \tag{6}
```

The denominator is a unit modulo $`Q/g`$ and $`g`$ is subpower.

**Lemma.** Write $`m(K)`$ for the number of settings with key $`K`$. Then

```math
\sum_K m(K)^2\le N^{2+t+D+o(1)}. \tag{7}
```

For $`D>0`$ there is a power saving on the right. For $`D=0`$ and any fixed $`\epsilon>0`$ there is a power saving if the sum is restricted to $`m(K)\ge N^\epsilon`$.

## 1. Coincident keys

An ordered pair of settings with the same key satisfies

```math
u_1v_2 y_1\equiv u_2v_1 y_2\pmod Q. \tag{8}
```

Indeed clearing the unit denominators first gives this relation after dividing both sides and the modulus by $`g`$. For any fixed label $`y_1=y_2`$, equality of the residues forces $`u_1v_2=u_2v_1`$ by $`(y_1,Q)\le N^{o(1)}`$ and $`t<\mu-D`$. Thus the multiplicity with any fixed label at a key is subpower by $`(u_i,v_i)\le N^{o(1)}`$.

Let $`P_i=u_i v_{3-i}`$ and $`M=\gcd(P_1,P_2)`$. Restrict to a common limiting exponent

```math
j=[P_i/M]\le t.
```

If $`j=0`$, the total count of such pairs is at most $`N^{2+t+o(1)}`$ when $`D=0`$. Indeed given the first setting one may list $`P_i/M`$ at subpower cost, and (8) specifies $`y_2`$ up to subpower choices using $`[Q]=\mu`$. There are at most $`N^{2+t+o(1)}`$ first settings. This uses $`(M,Q)\le N^{o(1)}`$ and $`(P_i,Q)\le N^{o(1)}`$. In particular these pairs are negligible relative to the full square sum over keys with $`m(K)\ge N^\epsilon`$ if that restricted sum attains exponent $`2+t`$.

## 2. Applying the short-product estimate

Suppose a claimed bound fails and restrict to a subsequence with a square sum of exponent at least $`2+t+D`$ on the keys being tested. For the all-key upper bound in the case $`D=0`$, failure means a strict excess in this exponent. Keep a common dyadic range of $`M`$ containing a subfamily of the same exponent and take a limiting $`j`$ as above. By §1 and the number of settings, pairs with equal labels can be dropped in every case. Indeed for the restricted sum they give at most a subpower number of partners per first setting while the full number there is at least $`N^\epsilon`$. Also $`j+D>0`$ by the same argument when $`D=0`$.

On the remaining pairs use the coefficients

```math
B_i=(M,Q) P_i/M.
```

They satisfy $`B_1 y_1\equiv B_2 y_2\pmod Q`$ by (8). Both have exponent $`j`$, subpower gcd with $`Q`$ and subpower common gcd. The new records $`x,d,y_1,y_2`$ therefore obey (2) at height exponent $`j<A`$. By [the short-product estimate](short.md) they number at most $`N^{2+j+D-\delta}`$ for some $`\delta>0`$.

For each new record there are only subpower choices of $`B_1,B_2`$. Indeed their ratio is unique by taking cross determinants in the congruence and using $`2j\le 2-2D<\mu-D`$. The common factor is subpower. Recover $`M`$ at cost $`N^{t-j+o(1)}`$, then recover $`P_i`$ and factor them in subpower ways. This reconstructs both settings. Consequently the square sum cannot attain the assumed exponent. The contradiction proves the lemma.
