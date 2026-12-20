# The first sparse scale

[Main results and proof index](README.md)

[Results](README.md) · [Frequency bound](frequencies.md)

## 1. Keeping the degrees after changing scale

Use the [second setting](README.md#2-projecting-again). Suppose the claimed cell count fails by a fixed power on a subsequence. Write $`W=P^s`$. Partition the $`b`$ at width $`1/\lceil P W\rceil`$ and the $`z`$ at width $`1/\lceil W\rceil`$, calling these the source and target intervals. We use their centers as representatives. Since $`W\lesssim Q`$, each original link induces a link of representatives with error $`\lesssim1/W`$.

Sort both types of intervals by the dyadic numbers of original points they contain. Keep a pair of bands carrying $`\gtrsim RP`$ retained links. Let the numbers of intervals in these bands be $`D,J`$, with respective occupancies $`\asymp B_1,\asymp B_2`$. We can ignore any intervals supporting no links. A single original $`b`$ supports $`\lesssim P`$ links by spacing of the original $`z`$. A single original $`z`$ supports $`\lesssim P`$ links by the hypothesis on $`(q,z)`$. Hence

```math
D B_1\asymp_* J B_2\asymp_*R.
```

Keep $`\gtrsim D`$ source intervals supporting $`\gtrsim P B_1`$ links each.

Each of these intervals has $`\gtrsim P`$ distinct labels, since any label contributes $`\lesssim B_1`$ links. Also a given label sends its representative near only $`\lesssim1`$ target intervals by spacing, so that it contributes $`\lesssim B_2`$ links by the hypothesis on $`(q,z)`$. It follows that $`B_1\lesssim B_2`$, or $`D\gtrsim J`$.

In the other direction apply [centered projection (3)](../dense-completion/completion.md#1-a-centered-estimate) to the source representatives with resolution $`PW`$ and these $`J`$ target intervals. This gives

```math
D P\lesssim D J P/W+P\sqrt{DJ}.
```

Here $`J/W`$ saves a power by the assumed failure. We have proved $`D\asymp_*J`$.

In particular $`D/P^2`$ saves a power. [Theorem 1](README.md#1-a-graph-of-angles) now applies with rows given by the retained source representatives, with its parameters $`Q,R,L`$ equal to $`W,D,P`$, respectively, up to subpower factors. We get a cover at $`(PW,D)`$, reaching $`\gtrsim D`$ of these representatives. Increasing every width by an absolute factor includes the corresponding $`\gtrsim R`$ original $`b`$.

## 2. Returning to the original rows

Restrict the cover to denominators $`d`$ and widths $`U`$ in single dyadic bands at $`d_0,U_0`$, still covering $`\gtrsim R`$ original $`b`$. There are $`\lesssim D/(d_0U_0)`$ denominators. The incoming edge lower bound and the upper bound per original row show that $`\gtrsim K`$ original rows each have $`\gtrsim P^{1-t}`$ different primes $`p`$ for which

```math
\|p x-a/d\|\lesssim U_0/(P W)
```

with some denominator in this family. We used the spacing of $`b`$ for a given $`p,x`$ and $`Y\gtrsim PW`$. The inequalities persist within $`1/X`$ of the row by increasing the common slack.

Apply the [raw estimate](../raw-center-tail/tail.md#1-statement) to all distinct integers $`pd`$ obtained by taking any of these denominators and any prime in the common range, with a common radius $`\asymp_*d_0U_0/(PW)`$ large enough for the preceding inequalities. There are $`\gtrsim P^{1-t}`$ hits at every point of these neighborhoods, since the product multiplicity is subpower. Their mean is

```math
\lesssim D/W,
```

saving a power. Use the version of the estimate for the count left over after deleting one most populated center. Outside a set of measure at most

```math
P^{-3+3t+o(1)}=o(K/X)
```

by $`3t<1+\beta`$, we can make this remaining count smaller than half the common threshold supplied by the original row edges. Thus the neighborhoods of $`\gtrsim K`$ original rows contain points at which the center receives hits from $`\gtrsim P^{1-t}`$ of the original primes, again by the divisor bound.

The reduced denominator $`b_0`$ of this center divides each corresponding product $`pd`$. Since $`b_0`$ is polynomially bounded, some such prime does not divide $`b_0`$. Then $`b_0\mid d`$ for its corresponding denominator.

Each of the rows just found is within $`\lesssim U_0/(P^2W)`$ of a fraction with one of the denominators $`d`$. Cover with these denominators and a common width $`\lesssim U_0 Q/W`$ at resolution $`X`$. Its cost is

```math
\lesssim D Q/W\lesssim Q.
```

By spacing at most $`\lesssim Q`$ rows can lie in those arcs, contradicting $`Q=KP^{-\beta+o(1)}`$. This proves the cell count. Taking $`s=k-\beta`$, the upper bound $`R`$ on the count and $`\beta<2t`$ force $`k-\beta>2`$ and $`k-2t\ge2`$, proving the last assertion.

## 3. Interface with the mixed graph

In [Finer Rows, Graphs §1](../finer-rows/graphs.md#1-two-sets-of-neighbors), at $`\sigma=0`$ use the selected vertices $`(r,b)`$ at each $`z`$ surviving the first restrictions of that section as links $`(b,r,z)`$. There are $`\gtrsim RP`$ links, each $`(r,z)`$ has subpower multiplicity, and the stated full degree at $`b`$ is exactly the requirement in the second setting of [the statement](README.md#2-projecting-again). This also works at the limiting values $`\beta=1/3,\ 1/4\le t\le1/3`$. Theorem 2 needs only spacing at the original rows. It remains available after taking a diagonal sequence that loses a power bound on their assignments.
