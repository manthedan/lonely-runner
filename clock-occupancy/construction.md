# Choosing the clocks

[Main results and proof index](README.md)

## 1. The slow event

Return to [Theorem 1](README.md#2-a-supported-law). Take the [scale decomposition](../residual-occupancy/scale.md#1-three-parts-of-the-other-list) on a subsequence. This gives the lists $`H^-,H^0,H^+`$ after $`o(N)`$ deletions, with

```math
\max H^-=o(A),\qquad
\max H^-=o(\min(H^0\cup Y)).
```

The upper list $`H^+`$ may be dropped, and $`W=H^0\cup Y`$ satisfies the large pair-height condition. Only $`W`$ contributes to the limiting roots at scale $`A`$. These facts are independent of the units. The argument about $`o(N)`$ deletions applies jointly at countably many clocks, since each clock has the original marginal law.

For any compact speed range $`[1/K,K]`$ and integer $`l\ge1`$, let $`B_{K,l}`$ mean that some ordinary $`Y`$ hit has no $`H^0`$ root in this range with $`a\in l^{-1}\widehat{\mathbb Z}`$ at its center. We have

```math
\Pr\{H^-\text{ misses and }B_{K,l}\text{ fails}\}=o(1) \tag{11}
```

at the original sample by [the finite-window implication](../residual-occupancy/scale.md#2-a-finite-window-of-other-roots). This assertion involves no auxiliary tags. The same holds at any single transformed sample having the same law.

The transformations of the quotient sample are translations $`T_\xi`$ of the finite component by $`c_{\xi,N}`$ and simultaneous dilations $`D_q`$ of both components by $`q\in\mathbb Q_{>0}`$. They preserve the uniform law, with changes of representative by rational translations in both components. They give the clock actions of Theorem 1 exactly, since $`\xi\mapsto c_{\xi,N}`$ is rational-linear. In particular $`D_q T_\xi=T_{q\xi}D_q`$.

For a finite set $`\mathcal T`$ of elements $`g=D_q T_\xi`$, let $`E_{\mathcal T}`$ mean that $`H^-`$ misses in every transformed sample $`g(t,\beta)`$, $`g\in\mathcal T`$.

## 2. Clearing a fixed period

Let $`d`$ be a positive integer such that $`dq\in\mathbb Z`$ for every $`g=D_qT_\xi\in\mathcal T`$. We can increase $`d`$ by divisibility as needed. Write $`b`$ for the integer in $`[0,d)`$ representing $`\beta\bmod d`$. Then

```math
x=(t-b)/d
```

is uniform modulo one. Using $`y=(z-b)/d`$, a slow hit on $`h`$ at $`g`$ has equations

```math
|Nw(x-y)|\le1,\qquad w(c_{\xi,N}/d-y)\in\widehat{\mathbb Z},
  \qquad w=dqh\in\mathbb Z.
```

In fact $`w(\beta-b)/d`$ is integral at every prime. Thus the hit occurs for some rational $`y`$ if and only if

```math
\|w(x-[c_{\xi,N}/d])\|\le1/N. \tag{12}
```

In particular $`E_{\mathcal T}`$ is an event (2) on the lists $`dq H^-`$, with shifts given by

```math
(u_\xi)_p=\sum_j \xi_{p,j}\rho_{p,j,N}/d.
```

Only a fixed finite set of primes occurs. The union of the lists is in the required class by [stability under finitely many integral multiples](../diffuse-exchange/README.md#1-concentration). The merged mean in (4) is at most $`2C|\mathcal T|`$, since each transformed label has hit probability $`2/N`$.

## 3. Reading fast patterns

Consider cluster tests at clock zero on $`W`$ in compact speed ranges, with finite coordinate $`a\in e^{-1}\widehat{\mathbb Z}`$ and $`ea`$ read modulo $`d`$, for a fixed positive integer $`e`$. Such roots have

```math
n=ev(z-b)\in\mathbb Z,\qquad ea\equiv -n\bmod d,\qquad
N(edvx-n)=(ev/A)s. \tag{13}
```

Use the list $`edW`$ and level $`D=d`$ in (3). The label $`edv`$ at $`n/(edv)`$ supplies $`g=\gcd(n,ev)`$ and $`n/g\bmod d`$. A second label $`w\in W`$ contributes at this center if and only if $`(ev/g)\mid ew`$, in which case its numerator in (13) is

```math
\frac{ew}{ev/g}\cdot\frac n g.
```

Its residue modulo $`d`$ is therefore available. The real interval for a test at $`s`$ maps to one for the error at $`edv`$ by the last equation of (13).

Thus any cluster pattern specified by finitely many capped counts in label and residue cells, vanishing on the empty root window, can be tested by electing one representative from the window at each distinct center and retaining it exactly when the pattern holds. Use bounded real intervals, so all error tests stay bounded. This works also with two such patterns and two separate elections, counting pairs at **different** centers. The list $`edW`$ retains its pair-height bound, and is faster than all $`dqH^-`$ by a diverging factor.

## 4. Selecting the units

Independently sample the units at all primes. By [Theorem 2](README.md#3-the-finite-comparison), for each fixed finite $`\mathcal T`$ and $`d,e`$ as above, the errors in (4) tend to zero in probability. Include the single-count errors. In particular on choices for which these errors vanish,

```math
\Pr(E_{\mathcal T})\ge e^{-2C|\mathcal T|}-o(1).
\tag{14}
```

There are countably many such requirements using integer bounds for the error boxes. For the first $`k`$ requirements the probability that any error exceeds $`1/k`$ tends to zero. A slow diagonal choice of $`k`$ gives deterministic units with all required errors tending to zero. The bounds, using the supremum over tests, hold even for additional deterministic labels chosen **after** these units.

If $`\gamma`$ is any other fixed clock, first replace the quotient sample by $`T_\gamma(t,\beta)`$. This preserves its law and sends the conditions defining $`E_{\mathcal T}`$ to those for $`\mathcal T T_{-\gamma}`$, already included in the choice of the units. Thus at each clock separately we have first-moment factorization up to $`o(1)`$ and the factorial pair upper comparison up to $`o(1)`$ for all the compact tests of §3. We require no comparison for mixed pairs from two clocks.
