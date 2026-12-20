# Small squares in the frequency plane

[Main results and proof index](README.md)

Use [the incidence assumptions](README.md#1-setting).

**Lemma 4.** Let $`R\asymp_*P^{-1/3}`$. Suppose $`\mathcal C\subset G`$ is $`R`$-separated and at every $`\xi\in\mathcal C`$ there are $`\gtrsim P^{2/3}`$ points of $`\mathcal D`$ within distance $`R`$. Then $`|\mathcal C|\lesssim1`$. We may replace the radius of the count by any fixed multiple of $`R`$.

## 1. Lines at a frequency

Every square of bounded side in the plane contains $`\lesssim P^{2/3}`$ lifts of points of $`\mathcal D`$. This follows as in the [incidence count for a third frequency](../dual-triples/dual.md#4-incidences-for-the-third-frequency). Indeed, first use a square of side $`1/10`$. For each $`y\in Y`$ at most one line of the form

```math
\xi\cdot y=n,\qquad n\in\mathbb Z
```

meets the square. These lines are distinct by nonproportionality. A point $`z`$ in the square lifting a member of $`\mathcal D`$ is on at least $`\gtrsim P^{2/3}`$ of them by (1). With $`M`$ such points and $`A`$ incident lines, Szemerédi–Trotter gives

```math
M P^{2/3}\lesssim (M A)^{2/3}+M+A.
```

Using $`A\lesssim P^{4/3}`$ proves the upper bound on $`M`$. If $`M\gtrsim P^{2/3}`$, the same inequality gives $`A\gtrsim P^{4/3}`$. Also, the number of these lines through any one of the counted points $`z`$ is at most $`\lesssim P^{2/3}`$, by triangulation in the unit square of the corresponding lattice $`L_z`$ of determinant $`\asymp_*P^{-2/3}`$.

For each $`\xi\in\mathcal C`$ choose a lift and apply this argument in its square of radius $`R`$, or the fixed multiple in the statement. The number of points of $`\mathcal D`$ in the square is counted without ambiguity for large $`P`$. Indeed a nonzero element of $`\Lambda^*`$ has norm at least $`1/2`$, as it pairs nontrivially with one of two independent elements of $`Y`$. Use the incident lines to obtain a set $`A_\xi\subset Y`$ of $`\gtrsim P^{4/3}`$ directions with specified integers $`n_\xi(y)`$ and

```math
|n_\xi(y)-\xi\cdot y|\ll R. \tag{6}
```

For any subset of $`A_\xi`$ of size $`\gtrsim P^{4/3}`$ the corresponding vectors $`(y,n_\xi(y))`$ span dimension three. Otherwise, since the directions span dimension two, the last coordinate is linear in $`y`$ on this subset. The lines would all pass through one point. Every counted lift except possibly that point would be incident to at most one such line. This gives at most $`\lesssim P^{2/3}`$ lines in the subset by the two upper bounds above.

## 2. Two squares with many common directions

By Cauchy on $`Y`$ there is one $`\xi\in\mathcal C`$ for which $`\gtrsim|\mathcal C|`$ of the $`\xi'\in\mathcal C`$ satisfy

```math
|A_\xi\cap A_{\xi'}|\gtrsim P^{4/3}.
```

We assume $`\mathcal C`$ nonempty. For each such $`\xi'`$ consider the four-dimensional lattice

```math
\left\{\left(y,\frac{n-\xi\cdot y}{R},\frac{n'-\xi'\cdot y}{R}\right):
y\in\Lambda,\quad n,n'\in\mathbb Z\right\}.
```

It has determinant $`d/R^2\asymp_*P^{-1}`$ and by (6) at least $`\gtrsim P^{4/3}`$ points in a fixed bounded box. These points cannot span all four dimensions, since a full-dimensional triangulation with all lattice points as vertices would give a count $`\lesssim P`$. Here and in dimension three the number of simplices is at least the number of vertices divided by one more than the dimension, and each has volume at least the lattice determinant divided by the factorial of the dimension.

The points span exactly dimension three by §1. The lattice in this span has determinant $`\lesssim P^{-4/3}`$ by the same triangulation within the span. Its primitive dual normal therefore has norm $`\lesssim P^{-1/3}`$. Indeed, the normal is a dual vector pairing to $`1`$ with a completing basis vector of the four-dimensional lattice. The distance of that basis vector from the span is the ratio of the full lattice determinant to the determinant within the span.

Writing out this dual normal gives

```math
(v+b\xi+c\xi',\, Rb,\, Rc),\qquad
v\in\Lambda^*,\quad b,c\in\mathbb Z,
```

with $`|b|,|c|\lesssim1`$ and $`\|v+b\xi+c\xi'\|\lesssim R`$. We have $`c\ne0`$ by the spanning assertion at $`\xi`$. At the fixed $`\xi`$, there are $`\lesssim1`$ choices of $`b,c`$. For each, $`\xi'`$ is within $`\lesssim R/|c|`$ in $`G`$ of one of the $`c^2`$ solutions of $`c\theta=-b\xi`$. By $`R`$-separation there are $`\lesssim1`$ possibilities in total. This proves the lemma.
