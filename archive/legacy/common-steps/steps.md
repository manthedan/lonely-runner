# Divisors at a common denominator

[Main theorem](README.md#1-statements) · [Arc overlaps](overlap.md)

Keep the assignment (1) of Arc Overlaps on measure $`\gtrsim M/N`$. We can pass to subsequences with limiting exponents for all scales. To justify this convention, failure to produce all the required subpower comparisons along a sequence would give a fixed positive tolerance exponent for which they fail infinitely often, and one can first restrict to those instances.

## 1. One role

Treat each role in turn. In this section suppress its index, writing $`M`$ for its own length and

```math
Y=Nh,\quad X=Y M,\quad K=h M^2,\quad U=X W.
```

By (2) and (4),

```math
1\lesssim U,\qquad (\#\mathcal D) Q U\asymp_*K,\qquad
Q U\lesssim K. \tag{5}
```

The assignment $`t=a/q+u/X`$ has $`|u|\asymp U`$, allowing also the subpower comparison to one there.

We will use the alternatives in [Joint Large Values Assignments §4](../joint-large-values/assignments.md#4-a-single-ordinary-test) as in [Wiener Cubics Residual §3](../wiener-cubics/residual.md#3-rational-assignments). Here the goal is to retain the divisors produced in that argument. We record the input checks.

In the scale assumptions of those arguments we may replace $`N`$ by $`N'=\min(N,\lfloor Y\rfloor)`$ and $`h`$ by $`Y/N'`$. Indeed $`N'\asymp_*N`$ by Arc Overlaps §1. Thus $`Y`$ and $`X`$ are unchanged, $`K`$ changes by a subpower factor and $`|V|\le N'`$. We have $`1\le Y/N'\le H`$ eventually and $`N'\ge H^{5/2+1/20}`$. Divide coefficients and profiles by common subpower bounds as in [Conditional Peaks §2](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments), absorbing also any normalization change.

For $`U`$ of positive exponent we have $`|G|\gtrsim1`$ by Arc Overlaps §2 and use $`V_q=V`$. For $`U\asymp_*1`$ take instead

```math
V_q=\{v\in V:(v,q)\le B q/M\}
```

with a suitable common subpower $`B`$. The sum on $`V_q`$ has magnitude $`\gtrsim1`$. Indeed if $`q\le h M H^\eta`$, the residual on this arc omits precisely $`q\mid v`$. If $`q>h M H^\eta`$, the multiplicity contribution from such labels in $`G`$ is $`O(H^{-\eta+o(1)})`$. In this latter case any different subtraction with magnitude at least $`|R|/2`$ is excluded up to negligible measure by the final overlap bound of Arc Overlaps §2, since equal reduced centers are impossible. Thus $`|G|\gtrsim1`$ in that case. Among $`q\nmid v`$, the terms outside $`V_q`$ have $`\|v a/q\|>B/M`$. The offset costs $`\le|u|/M`$. As in the cited Wiener Cubics argument, choose $`B`$ to dominate $`2\max |u|+2`$ and make $`M B^{-j}`$ negligible with the Poisson constants, using successively large fixed $`j`$. This proves the stated lower bound on the restricted sum.

Apply the cited ordinary alternatives with multiplier lengths $`L_0=L=M`$. These steps precede any use of progression exclusion. The label weights $`c_v`$ and the possible gcd restriction are exactly those admitted in Wiener Cubics Residual §3. Its verification uses no energy hypothesis. Thus, with $`F_q`$ the normalized exponential sum on $`V_q`$ with the original weights, we may retain a subset of assigned points of measure $`\gtrsim M/N`$ on which one of the following occurs throughout.

* At each point some multiplier $`m`$ has $`|m|\asymp_*M`$, $`(m,q)\asymp_*M`$ and $`|F_q(m t)|\gtrsim1`$.
* $`U\asymp_*1`$ and at each point some $`e\mid q`$ has

```math
\frac Mq\,e\,\frac{\#\{v\in V_q:e\mid v\}}N
\gtrsim1.
```

In either case, $`\gtrsim K/(Q U)`$ denominators contribute $`\gtrsim q U`$ in $`d u`$ measure each. This follows by (5), the total $`d u`$ measure $`\gtrsim K`$ and the upper bound $`O(q U)`$ per denominator. Restrict to those denominators.

In the first case there are subpower many choices of $`m`$ per $`q`$ by $`(m,q)\asymp_*M`$ and the divisor bound. Retain one choice per denominator giving $`\gtrsim q U`$ in $`d u`$ measure and put

```math
e=q/(m,q)\asymp_*Q/M.
```

The change of variable $`m t=m a/q+(m/M)u/Y`$ shows

```math
\sum_{a\bmod q}\int_{|z|\lesssim U}
|F_q(m a/q+z/Y)|^2\,dz\gtrsim q U.
```

The [grid estimate](../joint-large-values/assignments.md#1-a-large-fraction-of-a-grid) gives $`\gtrsim N^2`$ pairs of labels with $`e\mid(v-w)`$ and $`|v-w|\lesssim Y/U`$. Hence there are subpower many choices for $`e`$ by the divisor bound. Also one fixed label has $`\gtrsim N`$ partners in a translated progression of step $`e`$ and length $`\lesssim 1+Y/(U e)`$, so $`eU\lesssim h`$.

In the second case $`e\lesssim q/M`$ by the restriction on $`V_q`$. Thus $`e\asymp_* Q/M`$ and $`\gtrsim N`$ labels are divisible by $`e`$. Again only subpower many $`e`$ are possible, and one gets the same progression conclusion and $`eU\lesssim h`$ since $`U\asymp_*1`$.

In both cases the retained $`q`$ number $`\lesssim M`$ since $`e\mid q`$ with $`q/e\asymp_*M`$ and only subpower many choices of $`e`$. Hence

```math
Q U\gtrsim h M,\qquad e U\asymp_*h.
```

Thus the progression length is $`\lesssim N`$ and

```math
W\asymp_*1/(N Q),\qquad e\lesssim h. \tag{6}
```

We can fix one such divisor $`e`$ and retain $`\gtrsim M/N`$ measure with this divisor of the assigned denominator.

## 2. Combining roles

Proceed in this way successively through all roles. The assignment always retains $`\gtrsim M/N`$ measure, and previous divisibilities persist. Use $`M=M_1`$ again. We have fixed integers $`e_i\asymp_*Q/M`$ for which $`e_i\mid q`$ on every retained assignment. By (6), each denominator accounts for $`O(Q W)\lesssim1/N`$ measure. Thus $`\gtrsim M`$ distinct $`q`$ are multiples of all the $`e_i`$, so

```math
\operatorname{lcm}_i e_i\lesssim Q/M.
```

It follows that $`g=\gcd_i e_i\asymp_* Q/M`$ since the number of roles is fixed. For instance the ratio of the least common multiple to $`g`$ is the least common multiple of the ratios to the $`e_i`$, each of which is subpower. Every progression from §1 can now be covered by a progression of step $`g`$ with a subpower increase of length. Together with (6) this proves Theorem 1.
