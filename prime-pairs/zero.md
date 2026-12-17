# Cofactor prediction at a prime of full exponent

[Main results and proof index](README.md)

We extend [the iteration](../prime-cells/iteration.md). The argument gives an auxiliary version of cofactor prediction needed for the mixed heights argument. It does not claim that $`p_b`$ is unspecified when $`\gamma_c=0`$.

**Proposition.** Use any graph of [iteration §1](../prime-cells/iteration.md), with its two opposite caps, primed coefficients $`|b|=q t`$, $`|c|=p s`$ and $`g=[s]\ge0`$, $`v=[t]\ge0`$. Then on a further large family $`t`$ is specified by $`x,y,p`$. This includes $`g=0`$, allows parallel edges and needs no cap at $`y,z`$.

For the original triples, apply this at both anchors to specify $`s_a,s_b`$ by $`x,y,p_c`$ for all cofactor exponents. The stronger conclusion excluding the own prime for $`g>0`$ still uses [iteration §3](../prime-cells/iteration.md) and [the small-height lemma](../prime-cells/small.md).

## 1. A weighted path observation

The first-crossing argument of [the one-prime theorem §3](../high-primes/main.md) applies to graphs as in iteration §1 when $`d`$ is a prescribed divisor of $`c`$ of exponent strictly below the common height exponent $`\alpha`$. It applies even without prime factors in the two coefficients, provided the other hypotheses stated there still hold.

For clarity, the path proof needs no lower bound on the anchor coefficient, and uses the speed comparisons only for a slow anchor, when $`y,z`$ are both fast. The two gcd hypotheses at the anchor and the coefficient gcd hypotheses give the same cancellation of interior factors. The opposite caps suffice for local divisor frequencies. Its last-step estimate now uses an aggregate bound for all parallel edges over $`x,G,y,z`$. This is $`N^{-\alpha+o(1)}`$ by the height check in iteration §1, since $`2\alpha\le2<\mu`$. All its estimates thus hold at the same exponents with these conventions. In particular if the sum of residual exponents $`S`$ is positive, the general first-crossing bound from iteration §3 reads

```math
\mu\le 2-2\beta+S+\min(p_l,p_r)\le2+p_l,\qquad
\beta=\alpha-[d],\quad p_r\le\beta.
```

## 2. The prime and residual cases

If no large subfamily specifies $`q`$ at $`x,y,p`$, apply iteration §2. That argument works unchanged until $`g' =g+v-f`$ even when $`g=0`$. Indeed it needs only $`s_i=N^{g+o(1)}`$, and all gcd deletions involving $`s_i`$ are automatic for $`g=0`$. If the maximal specified exponent $`f`$ is less than $`v`$ then $`g'>0`$, the next opposite and own prime exponents are both $`[q]>1/2`$, and the next increase is at least $`v-f>0`$. The remainder of the iteration applies and gives a contradiction.

On the other hand if $`q`$ is specified on a further large family and $`g>0`$, apply §1 with $`d=p`$ and prescribe $`q`$ on the left. Then $`p_l\le v<1/2`$, so $`S=0`$. This already specifies the entire $`b`$ by $`x,y,p`$, giving the desired conclusion, without having to exclude this case.

It remains to take $`q`$ specified and $`g=0`$. Choose $`F\mid b`$ of maximal specified exponent at $`x,y,p`$, requiring $`q\mid F`$. Fix $`F,G`$ at each setting and write $`r=b/F`$. Suppose $`h=[r]>0`$. Then $`h\le v<1/2`$. As in iteration §2, pair with weights $`p w_1 w_2`$ and discard negligible pairs to get $`(r_1,r_2)=N^{o(1)}`$. The equation becomes

```math
\frac{a_1r_2-a_2r_1}{p}X + r_2 s_1 Z_1-r_1 s_2 Z_2=0.
```

Here $`[p]=\alpha`$, so the first coefficient is integral of size at most $`N^{h+o(1)}`$. The other two coefficients have exponent $`h`$, since both $`s_i`$ are subpower. The same projected-cap proof in iteration §2 gives the two opposite caps at $`x,z_1`$ and $`x,z_2`$. All hypotheses for §1 persist with height $`h`$ and no need for prime factors. In fact the within-edge gcd follows from $`(r_1,r_2)`$, and the gcd of $`r_2s_1`$ with $`X Z_2`$ is subpower by the original deletions, likewise on the other side.

No positive-exponent factor of $`r_2s_1`$ is specified at $`x,z_1`$ on a large family. Otherwise the first edge would specify a positive-exponent factor of $`r_2`$ after canceling $`s_1`$. At each $`x,y,p`$ choose a first edge maximizing the weight of second edges covered by its list. Since $`p\sum w_1\le N^{o(1)}`$, such lists would specify a positive-exponent factor of $`r`$ by $`x,y,p`$ on a large family, contradicting maximality of $`F`$ by multiplication. Symmetry gives the same conclusion at the other end.

Apply §1 at $`d=1`$ and height $`h`$. Both residual exponents equal $`h`$ by the preceding paragraph, so $`S=2h>0`$, forcing $`\mu\le2+h<5/2`$. This is impossible. Thus $`h=0`$, and the specification of $`F`$ gives that of $`t`$. This proves the proposition.
