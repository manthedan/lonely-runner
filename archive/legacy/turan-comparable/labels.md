# Comparable labels on projected directions

[Statement](README.md) · [Dilations](divisors.md) · [Polynomial](polynomial.md)

## 1. Choices and counts

Write $`s=s_N`$. Use

```math
h=\left\lfloor\min\left((N/(s+1))^{1/20},
(\log m)^{1/10}\right)\right\rfloor,\qquad D=h^2.
```

Both tend to infinity. Use the [projected box](../turan-box/construction.md#1-projecting-the-box) with $`M`$ a power of two in $`[m^6,2m^6)`$ and $`A`$ odd within one of $`\sqrt2 M`$. Thus $`w_\alpha=Mi+Aj>0`$ on the primitive directions $`\alpha=(i,j)`$ with $`J_\alpha=\max(|i|,|j|)\le m-1`$ that we use. The number of directions is at most $`(3/4+o(1))N`$, simply by excluding pairs of even integers before orienting. Define

```math
u_\alpha=D w_\alpha/(M m).
```

For any $`x>0`$ the number of directions with $`u_\alpha<x`$ and $`J_\alpha\le J`$ is

```math
O\big(J(1+x m/D)\big),\qquad 1\le J\le m. \tag{4}
```

Indeed at any fixed $`j`$ the index $`i`$ lies in an interval of length $`x m/D`$.

Use the primes in $`[h/2,h]`$. Put $`Q`$ equal to their product times the smallest power of two at least $`3D`$. Thus $`Q=m^{o(1)}`$. We describe the labels on each direction, all in

```math
[Q M m/D, 2 Q M m/D].
```

* When $`u_\alpha\ge1`$ use one label $`Q w_\alpha/d_\alpha`$. For $`u_\alpha\ge h`$ and at least half the primes not dividing $`w_\alpha`$, assign an available prime $`p_\alpha`$ by the [balanced rule](../turan-box/construction.md#2-prime-choices) and let $`d_\alpha`$ be the largest $`2^e p_\alpha\le u_\alpha`$ with $`e\ge0`$ integral. In all other cases of $`u_\alpha\ge1`$ take the largest power of two at most $`u_\alpha`$. Then $`d_\alpha\mid Q`$, since $`u_\alpha\le3D`$.
* When $`1/h\le u_\alpha<1`$ use **all** labels

```math
Q w_\alpha q,\qquad 1/u_\alpha\le q\le2/u_\alpha,
  \quad q\in\mathbb N. \tag{5}
```

* When $`u_\alpha<1/h`$ use no label.

Only $`o(N)`$ directions fail to get a prime, by (4) at $`x=h`$ and the prime assignment estimate. There are $`O(N/D)`$ directions in the second case by (4) at $`x=1`$. More precisely, for $`1\le X\le h`$, those with $`1/u_\alpha\in[X,2X)`$ number $`O(N/(D X))`$ by (4) at $`x=2/X`$, using $`Dh=o(m)`$. On each such direction (5) gives $`O(X)`$ labels. Summing over dyadic $`X`$, the number of labels on the second case directions is $`O(N\log(2h)/D)=o(N)`$, and the number of ordered pairs on common such directions is $`O(Nh/D)=o(N)`$. This fits the label budget.

## 2. Verification

The common interval for the labels follows from the two choices, and gives maximum size $`m^{7+o(1)}\le N^4`$. Across distinct directions the gcd of the labels divides

```math
Q q q'\gcd(w_\alpha,w_{\alpha'}),
```

where a label from the first case uses $`q=1`$. The gcd of the projections is at most $`2m^2`$ by the [determinant argument](../turan-box/construction.md#1-projecting-the-box), and $`q,q'\le2h`$. Thus across distinct directions

```math
H(v,w)\gg M/(m D h^2)>N^{4/3}.
```

All the labels are distinct, and the count in (1) follows.

Among the labels with a prime assignment every occurrence of a prime in an additive quadruple forces another, by reduction modulo that prime. The assignments have largest group size $`o(N)`$. The number of quadruples among these labels is therefore $`o(N^3)`$, choosing one label, another with its prime and one arbitrary label, then recovering the last from the equation. The $`o(N)`$ other labels also enter at most $`o(N^3)`$ quadruples. This proves (1).

Finally the [simultaneous divisor argument](../turan-box/construction.md#5-miss-probability) applies with the primes in $`[h/2,h]`$ and $`\lfloor h/3\rfloor!`$, giving miss probability bounded away from zero.
