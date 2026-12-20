# [THM_SIX_CONTACT](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let $`V_n\subset[1,5n/2]`$ with $`|V_n|\le n+o(n)`$ and $`p_n(V_n)=o(1)`$, and suppose a weak profile $`f`$ of Case 1 exists. Put $`\rho(r)=\prod_{p\mid r}(1-1/p)`$. Assume on each open interval $`I`$ in $`(5/4,2)`$ or $`(2,9/4)`$ and each class $`c`$ coprime to 12, whenever $`1-f`$ has positive integral on $`I`$ in class $`c\bmod 12`$, it does so also restricted to $`\rho>1-\epsilon`$ for every $`\epsilon>0`$. This includes arbitrary profiles on $`\mathbb Z_2\times\mathbb Z_3`$ by the mean tail bound, with no hypothesis on positions outside those bands. Then

```math
f(x,r)=1\quad\text{a.e. for } (r,6)=1,\quad
2-1/30-\epsilon_0<x<2+1/6+\epsilon_0 \tag{1}
```

for some absolute $`\epsilon_0>0`$. No condition on other mark classes is needed. The proof uses only the sign change under doubling at 3, a signed count on the *multiples* of 6 and the opposite unit marks.

Step 2 [finite comparison, uses THM_RIGHT_CONTACT Steps 1–5]. Keep the notation there including $`D\le L\le2D`$ and $`q=2n+D`$ odd, $`D<n/4`$, and require $`3\nmid q`$. Let $`E_6(L)`$ count present multiples of 6 up to $`L`$, $`M_6(L)`$ count even $`0<v\le L`$ with $`3\nmid q-v`$ and $`q-v`$ absent, and $`U`$ count even $`L/2<h\le D`$ with $`h\equiv q\bmod3`$. Then

```math
E_6(L)\le U+M_6(L)+T(D)+J_q+(q-1-\varphi(q))/2+|V|-n+1. \tag{2}
```

Indeed insert the $`M_6(L)`$ missing labels at cost one per label. These odd units at 3 cannot increase $`E_6,T,J_q`$. Now every negative $`R(2h)`$ outside the $`T,J_q`$ and nonunit losses either charges an odd $`w\le D`$ or uses $`h\le D`$ even. The odd charges require $`w=h`$ absent with $`z(2h)=1`$ or $`w=q-2h`$ present, hence are injective. For even $`h`$, absence of $`q-h`$ forces $`h\equiv q\bmod3`$. Then $`q-2h`$ has nonzero residue at 3. Uniqueness of $`2h`$ requires $`2h>L`$, so this costs at most $`U`$.

Step 3 [reserved odd charges]. Each selected multiple $`2h`$ of 6 through $`L`$ has $`z(2h)\ge2`$ because $`q-2h`$ is present. Hence $`R(2h)\ge1`$ unless $`z(h)=0`$. In that case $`h`$ is odd since otherwise $`q-h`$ is present. Its absence and $`z(2h)\ge2`$ rule out both charges at this odd $`h`$. Hence $`E_6(L)`$ is at most the sum of positive $`R(2h)`$ plus the unused odd charges from $`(D+1)/2`$ available. Substituting THM_RIGHT_CONTACT (2) gives (2).

Step 4 [uses THM_HIDDEN_HOLES Steps 4–7]. At every point of the relative essential support of omissions in a permitted class $`c`$, or at a one-sided limiting point at 2, take a diagonal free $`q`$ of that class approaching this position after scaling, with $`\rho(q)\to1`$ and $`J_q=o(n)`$. On the left require also THM_HIDDEN_HOLES (4) for $`v\equiv c\bmod12`$. All counts there pass to a subclass. The argument needs only these diagonal realizations at each such point. Use $`\alpha\in\{1,-1\}`$ for the residue of $`c`$ modulo 3. Let $`R_i,S_i`$ be the conditional profiles of odd and even marks respectively in residue $`i\bmod3`$. Write $`R_{c,12}`$ for the odd profile in class $`c\bmod12`$.

Step 5 [left cost]. At any such left point $`y`$, testing (4) on $`v\equiv c\bmod12`$ gives on $`5/4<t<2`$

```math
1-R_{c,12}(t)\ \le\ R_\alpha((y+t)/2)+S_0(|y-t|/2)
  \quad\text{a.e.}
```

The midpoint and difference traverse progressions of step six. Apply the two endpoint integrations of THM_BINARY_CONTACT Step 5 in each of the two classes $`c`$ with the same $`\alpha`$, using their essential hulls inside an interval $`I\subset(5/4,2)`$. Average to get

```math
\int_I R_\alpha+\int_0^{|I|/2} S_0\ge |I|/2. \tag{3}
```

At a left point $`y`$ also fold the signed list along $`q`$ on $`0<t<y/2`$ in each of the six input classes. Each sum of conditional profiles is at least one as in THM_HIDDEN_HOLES Step 6. The total integral is at most six. The same proof with arbitrary cylinder tests excludes a sequence of such points approaching 2, which would yield a tiling step. Hence both unit classes are saturated in a left neighborhood of 2. This also holds to the right by THM_HIDDEN_HOLES Step 7, using $`h`$ divisible by six there so that $`q-h,q-2h,q-4h`$ are all units at 2 and 3.

Step 6 [left equality excluded]. Denote the smaller left and right widths of odd-unit saturation by $`a,b`$, capped at $`3/4,1/4`$ respectively. Fix $`0<d\le\min(b,1/6)`$. Suppose $`a\le d/5`$. At the left endpoint $`y=2-a`$ one sign $`\alpha`$ gives the folds of Step 5. Put $`T=a+d\le1/5`$. For even input residue $`0`$ at 3 and $`0<t<T`$, the term at $`y+t`$ equals one. Thus the excess there alone, by (3) on $`(y-T,y)`$, is at least

```math
\int_0^T \left(S_0(t)+R_\alpha(y-t)\right)\,dt\ge T/2.
```

Total excess is at most $`6-3y=3a`$, so $`5a=d`$ and there is no excess elsewhere. In particular for even input residue $`\alpha`$, $`y+t`$ has opposite unit sign and is saturated. Hence $`S_\alpha=0`$ on $`(0,T)`$. If the other sign extends further left, then for even input residue $`-\alpha`$, $`y-t`$ is saturated for small $`t>0`$, forcing also $`S_{-\alpha}=0`$ there. At equal widths apply this same argument from the opposite endpoint sign with the roles exchanged. Either way, almost all small even labels coprime to three and their doubles are missing, impossible by the pure test of THM_HIDDEN_HOLES Step 7. Thus $`5a>d`$.

Step 7 [right equality excluded]. If $`0<b\le1/6`$, use Step 4 at $`2+b`$ with $`D/n\to b`$ and $`L/n\to\lambda=b+\min(a,b)`$ taking $`D\le L\le2D`$. Then $`T(D)=o(n)`$ since any contributing $`h`$ has $`n-D\le h\le5n/6`$. Also $`M_6(L)=o(n)`$ by the saturation and interval approximation. On inputs $`m\le L/2`$ divisible by 3 with $`\nu_2(m)`$ odd, the pure test supplies $`m`$ or $`2m`$ except on $`o(n)`$ labels. These pairs are disjoint and such inputs have density $`1/9`$. Therefore (2) implies

```math
\lambda/18\le (b-\lambda/2)/6.
```

This is $`5\lambda\le6b`$, against Step 6. Taking $`d=1/6`$ there now gives both strict inequalities in (1).

Step 8 [uniformity]. If no common $`\epsilon_0`$ works, take profiles contradicting (1) at widths approaching the stated ones. Their limit remains an actual Case 1 profile by THM_HIDDEN_HOLES Step 2. All Step 4 realizations remain available by lifting each fixed positive-density omitted interval to sufficiently late profiles before taking rough omissions there. A failure on the right along a subsequence supplies a Step 4 right endpoint exactly at $`2+1/6`$ for the limit by taking diagonal realizations from the shrinking intervals, where no uniform omission density is needed. Likewise a failure on the left supplies a left endpoint at $`2-1/30`$ with the same properties and a fixed sign. Steps 5–7 again contradict either event. In Step 6 at a supplied left endpoint one uses that either the opposite strip extends further or its own essential endpoint is there.


Step 9 [exact oracle]. The ternary_contacts replay checks 1,140 saturated systems with 13,463 negative comparisons, 96 reserved odd charges, 3 surviving even charges and 2,031 initial saturation insertions.
