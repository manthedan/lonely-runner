# The simultaneous contact estimate

[Overview](README.md) · [Testing the short vectors](average.md)

## 1. Restriction and contacts

Fix a finite tuple of positive-weight recurring classes under the [marked law](../prime-lattices/classes.md#1-marking-a-tuple), at fixed color and speed intensities. Points outside their union are called the complement. Write

```math
c=\text{complement point rate},\qquad
1+v=m-\sum_{\text{selected }C} W(C).
```

Lengths of all intervals lie in $`[a_0,b_0]`$ with $`a_0>0`$. On each real component use the complement gap probability $`G`$ and mean excess $`O`$ at the origin, as in [the gap and overlap calculation](../prime-contact/contacts.md#1-the-gap-and-overlap-calculation). If $`Z`$ is the number of complement intervals covering zero,

```math
G=\Pr(Z=0),\qquad O=\mathbb E(Z-1)_+=v+G.
```

Fix $`\gamma>0`$. Apply [the independent representative theorem](../prime-blocks/README.md#1-result) and its coverage consequence. The law may be restricted to an invariant set of positive probability. There are $`b`$ representative lattices and a constant $`\epsilon_0>0`$ such that whenever each lattice has a nonzero vector of length below $`\epsilon_0`$, the component satisfies

```math
G\le\gamma. \tag{10}
```

Indeed the selected intervals then cover zero with probability at most $`\gamma`$ and the entire process covers almost surely. On this restriction the complement intensities, including factorial pairs, are unchanged by [the joint construction](../prime-contact/lattice.md#2-a-joint-law-on-flags-and-samples). The representative lattices satisfy the inputs to [the prime average](average.md). In particular (10) occurs with positive probability.

Use complement roots $`i`$ with interval endpoints $`L_i,R_i`$. Fix $`0<\delta<a_0/2`$. For $`0\le t<a_0`$, call the root successful if there is a distinct complement interval $`j`$ with

```math
L_i-\delta\le R_j\le L_i+t. \tag{11}
```

Choose one such neighbor by earliest right endpoint. Its center is strictly earlier than the root center by $`t<a_0`$. Write $`C(t)`$ for the expected rate of successful roots in each component. By (11) and (12) of [the cited calculation](../prime-contact/contacts.md#1-the-gap-and-overlap-calculation),

```math
O\ge\int_0^{a_0}(c-G/\delta-C(t))_+\,dt, \tag{12}
```

and the rate of complement roots having any complement partner with earlier center within distance $`D<a_0/2`$ is at most $`O/(a_0-2D)`$. Both are statements in each component.

## 2. The contact bound

Use the averages $`\mathcal M_{E,X}`$ of [Average §1](average.md#1-the-average), with each $`E_i`$ contained in the ball of radius $`\epsilon_0`$. We claim

```math
\limsup_{E\to0}\limsup_{X\to\infty}\mathcal M_{E,X} C(t)
  \le c^2(t+\delta)+\frac{v+\gamma}{a_0}. \tag{13}
```

Each summand of the average counts successful roots where every representative has a unique short primitive vector up to sign and all these vectors pass the finite test at the same prime $`p`$.

If the two points have distinct finite marks modulo $`p`$, use [the pair estimate](average.md#2-the-pair-estimate). Here $`I`$ requires two complement points satisfying (11), in order of increasing center time. At fixed labels the center displacement lies in an interval of length $`t+\delta`$. Thus $`c_I=c^2(t+\delta)`$. We can insert the good condition of that estimate since the chosen roots have rate at most $`c`$. This proves the first term.

If the finite marks agree modulo $`p`$, project to the common residue. By [the chosen-root bound](../prime-contact/lattice.md#3-change-of-scale-for-ordered-pairs) with ratio $`1/p`$, the expected count before normalization is bounded by the expected rate in the ordinary target of roots with the following two properties.

1. Every representative lattice contains a nonzero vector in $`E_i D(1/p)`$, with $`D(t)=\operatorname{diag}(t,1,\ldots,1)`$. Indeed all tested vectors survive since their physical finite coordinates are divisible by $`p`$.
2. The root has an earlier complement neighbor at distance at most $`D_p=(b_0+\delta)/p`$.

The first event has probability at most $`B/p^b`$ with $`B=\prod_i B(E_i)`$. To see this, count primitive vectors up to sign in each compressed ellipsoid by Siegel's formula and use independence of the representatives. The existence of any nonzero vector implies the existence of its primitive part there by convexity. The same event implies (10) since physical compression does not increase Euclidean norm. Within these components the second rate is at most $`(v+\gamma)/(a_0-2D_p)`$ for large $`p`$ by §1. After the normalization $`p^b/B`$, the prime average therefore costs at most $`(v+\gamma)/a_0`$ in the limit. Finitely many omitted primes contribute zero in the limit at fixed $`E`$. This proves (13).
## 3. Removing the restrictions

Normalize (5) by $`\mathcal M_{E,X}1`$ to make a probability average. On its support $`G\le\gamma`$ and $`O\le v+\gamma`$. Average (12), applying convexity of the positive part. Take the limits $`X\to\infty`$ at fixed $`E`$ and then $`E\to0`$, using Fatou's lemma for the nonnegative integrand at each limit, (6) of [the average](average.md#1-the-average), and (13). This gives

```math
v+\gamma \ge
  \int_0^{a_0}
(c-\gamma/\delta-c^2(t+\delta)-(v+\gamma)/a_0)_+\,dt.
```

It holds for all $`\gamma>0`$ with $`v,c,a_0,b_0`$ fixed. In particular no uniform estimates are needed as the number of representatives or their dimensions and the restricted law change. Take $`\gamma\downarrow0`$ and then $`\delta\downarrow0`$. We obtain

```math
v\ge\int_0^1(a_0c-v-(a_0c)^2t)_+\,dt,\qquad
v\ge\kappa a_0/b_0,\qquad 2\kappa(1+\kappa)^2=1, \tag{14}
```

where the second inequality is [the scalar deduction](../prime-contact/contacts.md#3-the-numerical-inequality), using $`b_0c\ge1+v`$.
