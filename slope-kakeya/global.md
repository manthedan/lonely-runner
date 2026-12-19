# From local sets of directions to the whole plane

[Main results and proof index](README.md)

We finish the contradiction for [the planar configurations](adjacent.md). We use the notation there, so $`r=X^{1/3+\kappa}`$ with $`0\le\kappa\le1`$, $`J=X^{7/6}`$, and subpower factors in $`X`$ are suppressed. The only incidence input here is the [elementary point-line bound](../slope-shift/higher.md#5-reduction-to-lines-in-a-plane)

```math
I\ll m+l+(ml)^{2/3} \tag{1}
```

for $`m`$ points and $`l`$ lines.

## 1. Translations between sets of points

Use [the common step construction](common.md). Index the retained sets by $`i`$. We use their first-position point sets $`A_i`$ and the corresponding second-position sets $`B_i`$. With $`t>0`$ the common step, we have

```math
|A_i|,\ |B_i|\asymp X^2,\qquad
|A_i-A_i|,\ |B_i-B_i|,\ |A_i-B_i|\lesssim X^2.
```

The first-position points in each set are in one residue class modulo $`t`$, and the set has diameter $`\lesssim tJ`$. For each retained direction $`j`$ at $`i`$ there are $`x\in A_i`$, $`y\in B_i`$ with $`tj=y-x`$. The sets $`A_i`$ are disjoint. We have $`\asymp r^2`$ indices, at most $`\lesssim X^4r`$ distinct lines and $`\gtrsim X^4r^2`$ retained incidences. Each line has at most one retained incidence in any one set and at most $`\lesssim r`$ in total.

Connect indices $`i,i'`$ if they belong to a good triple from the final pruning in [the common step construction §3](common.md#3-choosing-one-step). For these indices a translate of $`A_{i'}`$ intersects $`A_i`$ in $`\gtrsim X^2`$ points, by the dense intersection proved there. By [the sumset triangle inequality](reciprocal.md#4-passing-to-sumsets), using this intersection as the intermediate set after translating, we get

```math
|A_i-A_{i'}|\lesssim X^2. \tag{2}
```

We use the incidences after pruning so that each index carries $`\gtrsim X^4`$ and each incidence has $`\gtrsim r`$ partners on its line in connected indices. Only the existence of the original parallel families is needed, so the connections remain fixed in the pruning.

## 2. Growth in a bounded number of steps

Start at a retained index and let $`m_a`$ denote the number of indices reachable in at most $`a`$ steps along the connections. We claim for fixed $`a`$ that

```math
m_{a+1}\gtrsim r\sqrt{m_a}. \tag{3}
```

The reached indices together have $`\gtrsim X^4 m_a`$ incidences. They use $`l\gtrsim X^4 m_a/r`$ lines since each line carries $`\lesssim r`$ incidences. Each of these lines has $`\gtrsim r`$ incidences in the enlarged family at step $`a+1`$. That family has at most $`\lesssim X^2 m_{a+1}`$ points. By (1),

```math
rl\lesssim l+X^2m_{a+1}+(lX^2m_{a+1})^{2/3}.
```

The first term is smaller by a fixed power. If the second suffices then $`m_{a+1}\gtrsim X^2 m_a`$, which implies (3) since $`r\le X^{4/3}`$. Otherwise $`m_{a+1}\gtrsim r^{3/2}\sqrt l/X^2`$, giving (3).

As $`m_0=1`$, this proves $`m_a\gtrsim r^{2-2^{1-a}}`$. In particular the indices reached in **six** steps carry at least

```math
\gtrsim X^4 r^2 X^{-1/24} \tag{4}
```

incidences, since $`r^{1/32}\le X^{1/24}`$.

## 3. A common partition of directions

Write $`A`$ for the initial set. By (2) and at most six applications of the sumset triangle inequality along paths, each reached set satisfies

```math
|A-A_i|,\ |A-B_i|\lesssim X^2,
```

using also the local difference bound in the second inequality. Put $`D_A=A-A`$. By [the covering and iterated sumset bounds](reciprocal.md#4-passing-to-sumsets), each $`A_i`$ and $`B_i`$ is covered by subpower many translates of $`D_A`$, and every fixed iterated sumset of $`D_A`$ has size $`\lesssim X^2`$. Thus if $`\mathcal J_i`$ denotes the primitive directions used by the incidences at this index, then

```math
|t\cdot\mathcal J_i+D_A|\lesssim X^2
```

because $`t\cdot\mathcal J_i\subset B_i-A_i`$. We use one orientation for each direction.

Choose a maximal disjoint family of translates $`tj+D_A`$ with $`j`$ ranging over the reached directions. Assign each reached direction to one of the chosen centers whose translate intersects its own. This partitions directions into cells, each with $`\lesssim X^2`$ directions since the corresponding vectors $`tj`$ lie in a translate of $`2D_A`$. Each $`\mathcal J_i`$ meets only subpower many cells. Indeed their disjoint translates are all inside $`t\cdot\mathcal J_i+3D_A`$, of size $`\lesssim X^2`$ by the same covering proof, and each translate has size $`\gtrsim X^2`$.

## 4. The second incidence estimate

For each cell $`c`$ take the lines in its directions and use as point set the union of the $`A_i`$ for reached indices using that cell. Write $`l_c,n_c`$ for the respective counts. Since a direction carries at most $`\lesssim X^{2+\kappa}`$ lines, we have

```math
\max_c l_c\lesssim X^{4+\kappa},\qquad
\sum_c l_c\lesssim X^4r,\qquad
\sum_c n_c\lesssim X^2 r^2.
```

Use (1) on each cell and sum. The linear terms are $`\lesssim X^4 r+X^2r^2`$. The remaining term is at most

```math
\left(\sum_c n_c\right)^{2/3}
  \left(\sum_c l_c^2\right)^{1/3}
  \lesssim (X^2r^2)^{2/3}(X^{8+\kappa}r)^{1/3}
  =X^4 r^2 X^{-1/9}.
```

All these bounds contradict (4). Thus no sequence with the stated planar incidence properties exists.
