# 5. If ordinary indices above half have positive mass

1. Assume the first case of [Anchors §4](anchors.md). We claim that almost all labels are ordinary, $`b=1`$. First no $`b>1`$ has positive mass below $`U=b/2`$. Otherwise combine (7),(8) on the same good set, using the same small interval of $`y`$ just above half in (10). Take $`\alpha`$ good, unit through $`B`$, and restrict the unit lift by $`A\alpha\equiv-1\bmod B`$, a positive-probability condition. The ordinary column $`r=1,m=0`$ is full by (7). All columns $`r=j,m=0`$ of (8) also qualify since $`j(1-y)<B/2`$. Their values sum to at least one, impossible by (10). This uses no independence between collinear columns.

2. All denominators are now bounded in the limiting profiles. Use $`A=0`$. For $`b>1`$, $`U\ge b/2`$, the unique noncentral representative is $`r=k b`$, $`k\ge1,\ |U-r|<b/2`$. Write $`g=(J,r)`$, so $`g\le k`$. Put $`a=r/g,\ K=J/g`$. Use $`t=1`$ unless $`a,K`$ are both odd, then use $`t=2`$. Thus $`t g\le2k`$, and Anchors §7 gives good $`\alpha`$ in the column $`m=t g`$ with positive conditional probability. Whenever

```math
2U>r+t g, \tag{12}
```

its position $`y=(U-tg/2)/r`$ is above $`1/2`$. The positive slope there contradicts the zero slope in the initial interval (7), by Anchors §6 applied on the **whole line**. In using this argument if $`y`$ lies inside the initial interval itself use (10) and distinct slopes. All such exclusions are almost everywhere in $`U,J`$, since $`dU=r\,dy`$ and the finite density in Anchors §7 is positive. For $`b\ge5,\ k\ge2`$ we have $`(k-1)b\ge2k`$, so (12) rules out this case. For $`k=1`$ the only survivors satisfy $`b/2<U\le b/2+1`$. Now take $`m=-t`$, with the same good-index calculation. Its $`y`$ is between $`1/2`$ and $`1/2+2/b`$, contradicting (7) for large enough $`b`$. This proves the bound without any moment in $`b`$.

3. With bounded denominators use any fixed lift by Anchors §§5–6. For **every integer** $`r`$ with $`|U-r|<b/2`$ we have $`r>0`$, and may choose the residue $`A\equiv-r/J\bmod b`$. It suffices to test countably many integer $`A`$. As in §2 we obtain

```math
2U\le r+g t,\quad g=(J,r),\quad
t=1+1_{\{r/g,\ J/g\ {\mathrm{both\ odd}}\}}. \tag{13}
```

In particular every integer $`U-b/2<r<U`$ divides $`J`$ with $`J/r`$ odd. Indeed for $`g<r`$ either $`t=1`$ or $`r/g\ge3`$, giving $`g t<r`$. For $`g=r`$ we need $`t=2`$. Consecutive positive integers cannot both have this property, since their 2-adic valuations differ. So $`b\ge4`$ is impossible, ignoring the null endpoints.

4. If $`b=3`$, write $`h=\lfloor U\rfloor\ge1`$. The preceding interval contains only $`h`$, hence $`U>h+1/2`$ (when $`h=1`$ this follows from $`U>3/2`$). For $`r=h+1`$ we get $`2U-r>h`$, hence $`r\mid J`$ by (13). Thus both $`h,h+1`$ are prime to 3, $`h\equiv1\bmod 3`$, and $`h`$ is even since $`J/h`$ is odd. In particular $`h\ge4`$. For $`r=h+2`$ we have $`g\le r/3`$, since $`3\nmid J`$. If $`h\ge10`$ then $`2U-r>h-1\ge2r/3`$, impossible. At $`h=4`$ we have $`r=6,\ g=2,\ t=1`$ since $`4\mid J`$, again impossible.

5. If $`b=2`$, $`U>1,\ h=\lfloor U\rfloor`$ is odd and divides $`J`$. For $`r=h+1`$ we have $`t=1,\ g\le r/2`$. Thus $`h\ge3`$ is excluded by $`2U-r>h-1\ge r/2`$. $`h=1`$ requires $`1<U<3/2`$. This last possibility is incompatible across lifts. For $`A=1`$, these labels use $`r=1,m=1`$ on $`1/2<y<1`$, so $`\alpha`$ is even since $`J`$ and $`\gamma`$ are odd. On odd $`\alpha`$ the ordinary columns therefore sum to one. They are unchanged at $`A=0`$, where the remaining labels use $`r=2,m=-1,\ y=(U+1/2)/2`$ in that cell (the only other column of these labels in the cell, $`r=2,m=0`$, has $`J=2\alpha`$ even and therefore value zero). Given odd $`J`$, $`\alpha=(J+\gamma)/2`$ is odd with probability $`1/2`$, a contradiction to (10) for any positive remaining mass.

6. This leaves only ordinary indices. The [integer argument](integer.md) concludes at this step.
