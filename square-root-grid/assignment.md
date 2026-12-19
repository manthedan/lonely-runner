# Rational assignment up to the square root

Use [the rational assignment setup](../width-source/rational.md#1-statement-and-scales), including the translated and smaller-speed versions. We prove the same assignment estimate for

```math
N=H^{\nu+o(1)},\qquad \nu>2.
```

Thus we exclude the assignment of $`\gtrsim K`$ representatives, on a dyadic band of denominators $`q\asymp Q`$ and real offset size $`U\gtrsim1`$, to at most $`\lesssim K^2/P^2`$ denominators, $`P=Q U`$. The loss convention is that $`\lesssim`$ permits a factor $`H^{o(1)}`$.

## 1. Inputs to the restriction estimate

Suppose such an assignment exists. Use [the argument of Witness grids §§1–4](../witness-grids/application.md#1-the-assignment) through (7) there. For clarity we specify the exponent requirements and the conclusions we use.

* In the smaller-speed case write $`D_0\asymp_* H^\omega`$, $`M=N/D_0`$ with $`0<\omega\le1`$. In the other cases $`D_0=1`$, $`\omega=0`$. We have $`D_0 K\asymp_*H^k`$, $`D_0 P\asymp_* H^p`$ with $`0\le p\le k\le2`$.
* The principal obstruction argument in §2 there applies unchanged. Its uses of $`D_0 Q/N\ll1`$, $`R_Z/N\ll1`$ and $`H^2/N\ll1`$ with fixed power savings hold since $`D_0 Q,R_Z\lesssim H^{3/2}`$ in that argument and $`\nu>2`$.

* The selection in §3 there and the windows of §4 need $`H^2/N`$ to save a fixed power. In particular $`U/M\lesssim H^2/N`$ and $`R/M\lesssim H^2/N`$ for the $`R`$ below. The small fixed spectral deletion exponent $`\gamma>0`$ can be taken as small as desired with the selected scales held fixed. We do not need any further bounds on $`p,k`$.

Here are the data from that selection. The chosen multiplier divisors $`d`$ are of size $`\asymp_*H^\beta`$, $`0\le\beta<1`$. The relevant operator on the first list has modulus $`A=C r`$ and length $`L=H/d`$, where $`C`$ is common, $`r=q/(q,d)`$, $`d/(q,d)\lesssim1`$. Thus

```math
R=r U\asymp_* H^{p-\beta-\omega}.
```

There are $`\lesssim D`$ choices of $`q`$ and also $`\lesssim D`$ choices of $`r`$, with

```math
D\lesssim H^{2k-2p}.
```

At each fixed $`q,d`$ we need the output only on a set covered by $`n\lesssim K/D`$ intervals of length $`\lesssim1`$, each specifying one residue modulo $`r`$. The modified operators in [the estimate (2)](gram.md#1-estimate) have removed spectral measure $`Y\lesssim H^{j\gamma}`$ with $`j`$ independent of $`\gamma`$.

The chosen projected multiplicity $`Z`$ grows by a fixed power by (5) of that application. The inputs on this piece are supported above residues having at least $`Z-1`$ witnesses in the family of reduced denominators, with

```math
1\le J\lesssim r R/M.
```

We can take $`Z/2`$ as witness threshold.

By (4) of that application, the sum of squared input norms over the distinct $`A`$ is $`\lesssim (H/D_0) Z`$. There are $`\lesssim H^\beta`$ choices of $`q,d`$ per $`A`$, and each output lift costs at most $`d`$ in squared norm. The summed restricted and lifted squared norm must be $`\gtrsim H^3/D_0`$.

## 2. Contradiction

Apply (2) of [the additive dual estimate](gram.md) and sum as above. Cancelling $`H^{2\beta}L^2(H/D_0)\asymp_* H^3/D_0`$, we obtain

```math
1\lesssim
  \frac{(1+Y^2) n Z J_0}{U r^2}
  +\frac{\sqrt{D J}}L+\frac{U D J}{L^2},
```

where $`J_0\lesssim D J/Z`$. Consequently

```math
\frac{n Z J_0}{U r^2}\lesssim\frac{K J}{U r^2}
  \lesssim \frac{K}{M}\lesssim H^{2-\nu},\qquad
  \frac{U D J}{L^2}\lesssim\frac{D R^2}{M L^2}
  \lesssim H^{2k-2-\nu-\omega}.
```

Both right sides save fixed powers. The middle term of the preceding inequality is bounded by the square root of the last up to a subpower since $`U\gtrsim1`$. Choosing $`2j\gamma<\nu-2`$ yields the contradiction.
