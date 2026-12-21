# Selecting a residual point

[The carrier theorem](README.md#2-a-carrier-theorem) · [Comparison](comparison.md)

## 1. A test and its translates

Use the law $`\mathbb P`$ with $`c_B\ge\epsilon`$ from the statement. Write $`W_D`$ for the states at the sites of $`C`$ in a region $`D`$. Their locations are known from $`B`$. We use $`\tau_u`$ for the transformation subtracting $`u`$ from the positions, and $`D_{1/m}`$ for simultaneous division by $`m`$.

Suppose the conclusion fails. There are an integer $`l\ge1`$, a bounded interval $`I`$ of positive length, and a test $`f`$ with $`|f|\le1`$ depending only on $`B`$ and $`W_{[-A,A]\times K}`$ for some finite $`A`$, such that

```math
\delta=\mathbb E\left[f\left(
  \frac{l Z_0(I\times lK)}{c_B |I|}-1\right)\right]>0. \tag{4}
```

Indeed tests against bounded rectangles suffice by measure determination, and the states in boxes $`[-n,n]\times (n!)^{-1}K`$ increase to the full observation given $`B`$. Use a sufficiently large box so that the tested rectangle also has its finite part in $`(n!)^{-1}K`$, with the test still detecting a change there by conditional approximation. We can use a rectangle with finite part a single translate of an open subgroup, and clear finite denominators by a common integer dilation. A finite translation within $`K`$ puts the target cell at $`lK`$. Equivariance permits the test to change under these operations. This gives (4) after a choice of sign.

For an integer $`P`$ tending to infinity define a probability $`\mu`$ on samples with an additional point $`(s,\lambda)`$ by

```math
d\mu=d\mathbb P\,\frac{
1_{[0,P]\times K}(s,\lambda)\, Z_0(ds,d\lambda)}
{c_B P}. \tag{5}
```

In particular $`B`$ has its original law and $`\lambda`$ is Haar on $`K`$ given $`B`$, by (2). For an integer $`d\ge1`$ let $`L_d=\lambda\bmod d`$. The joint law of the entire original sample and $`L_d`$ has density

```math
A_{d,j}=\frac{d\,Z_0([0,P]\times(j+dK))}{c_B P}
  \quad\text{at }j\bmod d
  \quad\text{against }\mathbb P\times\text{uniform}.
  \qquad
\|A_{d,j}-1\|_2\ll\sqrt{d/P}. \tag{6}
```

The norm estimate is uniform in $`j`$ by (3). The implicit constants may depend on the fixed restricted law.
## 2. A test using a single residue

For an integer $`m`$ let $`j=L_{lm}`$ with representatives from $`0`$ to $`lm-1`$. Consider the test

```math
F_{m,j}(\omega)=\frac1{|I|}\int_I
f\big(\tau_{(-u,0)} D_{1/m}\tau_{(0,j)}\omega\big)\,du.
```

Its absolute value is at most one. Given $`B`$ and $`j`$ it can be computed from the states with finite coordinate in $`j+mK`$ and time of absolute value at most $`A_0 m`$ for a fixed $`A_0`$. Indeed these include the preimage of the region of $`f`$ for every shift used. A test using an integral in $`u`$ can use any measurable versions, by Fubini. For deterministic $`j`$ its original expectation is $`\mathbb E f`$. In contrast, for $`m/P\to\infty`$,

```math
\mathbb E_\mu F_{m,L_{lm}}
  =\mathbb E f+\delta+O(P/m). \tag{7}
```

To verify (7), sum (5) over the $`lm`$ equally treated residues. In the transformed coordinates the chosen point belongs to $`(u+[0,P/m])\times lK`$. Thus the expectation equals

```math
\frac{1}{P/m}\int_0^{P/m}
\mathbb E\left[f\,
  \frac{l Z_0((I+v)\times lK)}{c_B |I|}\right]\,dv.
```

This is the convolution of the two real intervals, using the equality of the transformed sample law to $`\mathbb P`$. Changing $`I+v`$ to $`I`$ costs at most $`2v/|I|`$ in the integrand by (2). Apply (4).
## 3. The information lower bound

Put $`P=2^k`$. Use all primes $`p\in[P,2P]`$ and any one prime $`r\in[k^4,2k^4]`$. Take $`k`$ sufficiently large that these primes are distinct and prime to $`l`$. Use a common dyadic length

```math
T=2^{k+\lceil 4\log_2 k\rceil+c},\qquad
2^c>8 A_0+1
```

with fixed integer $`c`$. Let $`W_r`$ denote the states in

```math
[-T/2,T/2)\times (L_r+rK),
  \qquad \Lambda=(L_p)_{P\le p\le2P,\ p\ {\mathrm{prime}}}.
```

Write $`\mathcal I_\mu`$ for conditional mutual information with natural logarithms. We claim, uniformly over $`r`$,

```math
\mathcal I_\mu(W_r;\Lambda\mid B,L_{lr})
\ \ge\ c_1 P/k \tag{8}
```

for some fixed $`c_1>0`$.

Indeed put $`m=pr`$. Then $`F_{m,L_{lm}}`$ is a function of $`B,W_r,L_{lr},L_p`$ by the Chinese remainder theorem and the choice of $`T`$. Compare the actual joint law to the one with $`L_p`$ replaced by a new uniform digit independent of all the other observations. In the latter law the expectation is $`\mathbb E f+O(\sqrt{lr/P})`$, by (6) at $`d=lr`$, since $`W_r`$ only needs $`L_{lr}`$ and the original sample. The difference from (7) is at least $`\delta/2`$ for large $`k`$. Thus the relative entropy between these laws is at least $`\delta^2/8`$ by the total variation bound. This relative entropy equals $`\mathcal I_\mu(W_r;L_p\mid B,L_{lr})`$ since the marginal of $`L_p`$ given $`B,L_{lr}`$ is uniform.

The digits in $`\Lambda`$ are mutually independent given $`B,L_{lr}`$ by (5). Hence the sum of these conditional mutual informations is at most the left side of (8), by subadditivity of the conditional entropy after also giving $`W_r`$. The prime number theorem gives (8).
