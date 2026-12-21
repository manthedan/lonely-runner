# Returning to the original bins

[Assignments](values.md) · [Graph lemma](README.md#2-notation-and-proof-guide)

## 1. Many prescriptions

For a value $`z`$ in the list at $`v`$, let $`d(v,z)`$ count the projected edges it prescribes there as in [Values (21)](values.md#2-the-middle-edges). At a fixed label $`q`$, a given value prescribes $`\lesssim1`$ edges. Indeed (21) selects the branch $`J_q`$ modulo $`q^\sharp`$, leaving subpower choices by (3) and the range of $`J_q`$. At each branch the bin $`y`$ is fixed to within $`\lesssim1/Y`$ by $`q y=v+J_q+O(P^{1+o(1)}/Y)`$. Thus $`d(v,z)\lesssim P`$.

Two distinct values prescribe at most $`\lesssim1`$ common edges at a vertex, since $`q^\sharp`$ then divides the nonzero cross determinant of the values. Hence

```math
\sum_z d(v,z)\lesssim P^{1+\tau},\qquad
\sum_z d(v,z)^2\lesssim P^{2+\tau}
```

at each vertex by the projected degree bound and the square $`O(P^{4T+o(1)})`$ of the list size bound (20).

The number of retained incidences with middle vertex $`v`$ and middle value $`z`$ is

```math
\lesssim P\, d(v,z)^2(\ell P^{-\tau})^2.
```

Indeed in each auxiliary graph start both legs at $`v`$, using prescribed edges in both directions. A projected edge has $`\lesssim1`$ lifts at fixed $`p`$ by [Records §2](records.md#2-one-choice-per-auxiliary-label-and-bin). After choosing each prescribed edge we have $`\lesssim\ell P^{-\tau}`$ choices for the outer edge of the leg.

Sum using the square bound and $`\lesssim R P^{-2\tau}`$ possible middle vertices. This gives

```math
P R P^{-2\tau}(P\ell)^2
  \lesssim P R P^{-2\tau} P^{2+\tau}
(\ell P^{-\tau})^2.
```

It follows that $`\tau=0`$. We can therefore retain $`\gtrsim P R(P\ell)^2`$ incidences with $`d(v,z)\gtrsim P`$, by discarding terms with $`d(v,z)`$ below $`P`$ times a suitably small common subpower factor and using the first-moment bound. There are now $`\lesssim1`$ choices for the middle value at any middle vertex.

## 2. A common class

For one of these incidences, use the first middle edge, with data $`v=v_1`$, $`y=y_1`$ and label $`q`$, and the value $`z=v_1^*`$. This edge in the auxiliary graph gives an original pair $`(\mathfrak e,q)\in\Omega`$ with $`\mathfrak e=(x,p,y)`$. Set

```math
f=\frac{z+J_q}{q}.
```

Its height is at most $`H^{100}`$ for large $`H`$ by (19). By [the middle digit equality](values.md#1-short-lists-of-possible-values), $`z\equiv c_p(v)`$ modulo $`p^\sharp`$. Thus (13) gives

```math
f\equiv-I\pmod{p^\sharp}
```

since $`q`$ is a unit at $`p^\sharp`$. In particular the edge $`\mathfrak e`$ belongs to the class $`C(y,f)`$ in (8).

At fixed $`y,q`$ there are $`\lesssim1`$ possible $`v`$ by the coarse bin width. At each one $`J_q`$ is fixed and the number of remaining $`z`$ is subpower, so there are $`\lesssim1`$ choices of $`f`$. By [the defining exclusion for $`\Omega`$](bad.md#2-selecting-bad-pairs), at most $`\lesssim P H^{-\xi}`$ pairs can therefore occur at $`y,q`$. Each such pair specifies $`p`$ and the first middle edge in its auxiliary graph. The remaining edges admit at most $`\lesssim \ell P\ell`$ choices. Multiplying by the $`\lesssim R P`$ choices of $`y,q`$ gives

```math
\lesssim R P\cdot P H^{-\xi}\cdot P\ell^2
  =P R(P\ell)^2 H^{-\xi}
```

incidences. This contradicts the retained count since $`\xi=s^2/100`$ is fixed and $`P\le H`$.

This contradiction for the selected family proves Lemma 2. As explained in [the statement](README.md#1-result), it gives Theorem 1 in the stated range.
