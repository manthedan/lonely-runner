# A fixed comparison prime and the repeated seven direction

[Main results and proof index](../README.md)

Suppose $`p=7`$ in the [supplement](README.md). We give the changes to [the seven argument](../seven/) through its [angular estimate](../seven/angles.md). Put $`w=7/(3\ell)`$. In the sequential case use the same removal and limiting conventions.

The original row mean is at least $`7/3+w`$. All tested primes other than seven are still at least thirteen. The seven ranks and their short combinations apply verbatim, giving $`T_1<.546`$. For the marker calculation it suffices to use $`R_{29}`$ throughout and to keep the old lower bound of $`7/3`$. Use the following replacement for the table in Section 3 of the seven argument. The [seven checker](../seven/check.py) verifies both tables.

| Marker size | Cap | Input bound | Threshold | Tail |
| --- | --- | --- | --- | --- |
| 5 | 3 | .546 | .19 | .023 |
| 4 | 4 | .069 | .132 | .148 |
| 5 | 3 | .217 | .40 | $`2\cdot10^{-9}`$ |
| 4 | 4 | $`6\cdot10^{-9}`$ | .166 | .046 |
| 4 | 3 | .0461 | .285 | .00032 |
| 4 | 3 | .000321 | .332 | .000007 |

This gives $`T_1<10^{-5}`$ again. With $`D`$ the original mean deficit from two and $`Y`$ the probability of a row of size at least three, we have

```math
1/3+w+D-.00002<Y\le5/13,\qquad D+w<.0513.
```

For the last bound use $`D+w\le5/13-1/3+T_1+o(1)`$. In particular if $`w`$ is too large we already have a contradiction. The common step argument uses $`\gamma_{x_0}\le.04`$ in place of $`.025`$, possible since $`R_{29}(.04)<.305`$. Indeed $`Y-2D-.23-.04>0`$.

Use the original admissibility cutoffs. The cost of inadmissible labels is less than $`.0032+w/2`$ by (1) of the supplement. Put

```math
D_*=D+w/2,\qquad d=14D_*/13.
```

For the auxiliary distribution we have $`\mathbb E'A_0\le 14D/13+o(1)\le d+o(1)`$ and

```math
\begin{aligned}
  \delta&<14D/13+.0033+w/2\le d+.0033,\\
  y&>(14(1/3+w+D-.00002)-1)/13-.0033-w/2>.2787+d.
\end{aligned}
```

Thus the triangle argument, the lift and the angular estimate apply with this $`d`$, since $`D_*<.0513`$. In particular every support point over an admissible label has normalized character distance greater than $`1/4`$. The [common vacancy argument](vacancy.md) finishes the proof.
