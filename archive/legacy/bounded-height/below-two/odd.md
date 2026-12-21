# Substituting low odd speeds for the even strip

[Main results and proof index](README.md)

The [basic partner estimates](partners.md) and the first [split estimate](split.md) can use low odd speeds in place of part or all of $`E(s)`$. These variants hold with [the same active laws](weights.md). They use no extra digit hypotheses.

## 1. The replacements

At a lower gap $`Q=2-s`$ choose $`0\le m\le s`$. Put $`O(m)=3M_\eta(0,m;\ \text{odd})`$ and let $`u`$ run over odd labels in $`0<u<m`$. Write $`t=\min(s,2/3-2s)`$, $`a=4(c+t)-Q`$ and define the following subsets of this range.

```math
\begin{aligned}
  V&=\{u:4/9-s<u<5s/3-2/9,\quad u\equiv q\bmod4\},\\
  X_\epsilon&=\{u:\epsilon u<a,\quad u\equiv-\epsilon q\bmod8,\quad
    u\not\equiv\epsilon q\bmod3\},
    \qquad \epsilon=1,-1.
\end{aligned}
```

For the first split estimate take $`X=V`$. For the partner estimates take $`X=V\cup X_1\cup X_{-1}`$. In either case one may replace $`E(s)`$ by

```math
\boxed{\quad E(s-m)+O(m)+3\big(M_\eta(q+X)-M_\eta(X)\big).\quad} \tag{1}
```

Here $`q+X`$ is the image under translation by $`q`$ and each mass uses its own speed law, including its own tilt at the active prime. The sets involved depend only on the real and inactive coordinates. In particular no translation of an active law is needed.

With $`m=s`$, a simpler valid replacement for $`E(s)`$ is

```math
\begin{cases}
  O(s)-(2s-1/2)_+ &\text{in the first split estimate},\\[2mm]
  O(s)-\min\big(s/2,\ (3s/2-1/6)_+\big)&\text{in the partner estimates}.
\end{cases} \tag{2}
```

In particular there is no loss through $`s=1/4`$ and $`s=1/9`$, respectively.

## 2. The two removed rows

For each odd $`u`$ under consideration outside $`X`$, put

```math
w=(q-u)/2,\qquad v=(q+u)/2.
```

Remove the ordinary rows at $`u`$ and $`w`$ with pairs $`u,2w`$ and $`w,v`$, respectively. Their real positions satisfy

```math
1-s<w<Q/2<v<1.
```

The even speed $`2v=q+u`$ is available in the strip $`(Q,2)`$. The pair $`v,2v`$ is pure by $`v>1-s/2>7/9`$, and the pair $`w,2w`$ is pure if $`w>7/9`$. If $`w<7/9`$, use the [pure test](rows.md#1-geometry-and-limiting-marks) on $`w,2w,3w`$. Here $`w>1-s>2/3`$ so $`3w`$ is above two. These tests pay the two required units, leaving the full occupancy at $`u`$ unused.

The row at $`u`$ has no incoming charge since $`u`$ is odd and below $`c`$. The outgoing doubling can be dropped. There is no incoming ordinary doubling at $`w`$ from any index below $`c`$, since $`w>1-s>2c`$ and $`v>w`$. For the split estimate the other targets on $`I_s,K_s`$ have smaller position strictly between $`c`$ and $`1-s`$, since $`2x<1-s`$ and $`Q-3x<Q-1=1-s`$ there. Neither removed row can meet them.

For the partner estimates an altered source at $`h`$ has $`c<h<c+t`$, $`h`$ even and $`h\not\equiv-q\bmod3`$. Its doubled target meets the row at $`w`$ only if $`2h=(q+\epsilon u)/2`$. This requires $`u\in X_\epsilon`$, which we excluded. The partners used to pay for the increases in density use odd speeds below two, disjoint from $`2v`$ and from any $`3w`$.

It remains to check the third position $`3w`$ for $`w<7/9`$. It is divisible by three and injectively parametrized. It misses the new fourth positions on $`K_s`$ since $`2q-4h'`$ is a unit at three for every changed $`h'`$ there. The only old high index for $`3w`$ is $`3w-q`$, with real position

```math
(Q-3u)/2>1-2s.
```

If it fits among the old extras this index is in $`J_s`$, so its original extra was removed. A collision with an alternative $`2(q-r)`$ in $`J_s`$ requires $`w`$ even and

```math
r=q-3w/2,\qquad (Q+3u)/4<c+s.
```

Thus $`u<5s/3-2/9`$ while $`w<7/9`$ gives $`u>4/9-s`$. Even $`w`$ means $`u\equiv q\bmod4`$, so this case was excluded by $`V`$.

The partition into removed rows and retained rows depends only on real and inactive coordinates. Every change of variables preserves measure onto its image, with compact indices canceling real derivatives. At a weighted prime pure tests within each direction use invariance under multiplication by two and three. Each removed row contributes its one required unit on integration. The remainder of the original even strip above $`2-s+m`$ is untouched, as are the even labels $`q+X`$ in the used range. These payments give (1).

At $`m=s`$ the single residue modulo four defining $`V`$ has density $`1/4`$ on a real interval of length $`(8s/3-2/3)_+`$. The $`X_\epsilon`$ each have density $`1/12`$ over their intervals, whose lengths sum to $`\min(2s,(s+a)_+)`$. Thus the total normalized loss for the partner estimates is at most

```math
(2s-1/2)_+ +\tfrac14\min\big(2s,(4t+2s-2/3)_+\big).
```

This equals the loss in (2), by splitting at $`s=2/9`$ and $`s=1/4`$. There may be overlap of $`V`$ with $`X_{-1}`$, harmless for this upper bound.

## 3. Paying instead with upper mass

In the partner estimates one may instead retain any chosen parts of $`X_1,X_{-1}`$ outside $`V`$ in the odd substitution. For each corresponding predecessor $`h=(q+\epsilon u)/4`$, keep its original extra $`q+h`$ in place of the change in the partner argument. This removes the incoming reservation, with cost three times the actual mass at $`q+h`$ on these selected labels. All other payments hold since fewer increases in density are needed.

These high extras lie in $`U_6`$, are distinct, and meet neither changed $`J_s`$ extras nor third positions $`3w`$. The choice may use the real and inactive coordinates only. The price to subtract from (1) with the reduced $`X`$ is bounded above by

```math
\int_{((Q-m)/4,(Q+m)/4)\cap(c,c+t)}H'(x-s)\,dx.
```

Indeed the real indices of these predecessors lie in the displayed intersection. For $`m=s\le1/4`$ we have $`V`$ empty, so this integral or the actual mass on the predecessor images can be used as the entire loss from $`O(s)`$.
