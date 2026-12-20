# [THM_THIRD_PAYMENT](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [third multiple]. For actual Case 1 limits as in THM_UNIT_PRESSURE through $`C=9/4`$, there is an absolute $`\eta>0`$ such that all but $`o(n)`$ labels with

```math
5/3-\eta\le q/n<2,\qquad \rho(q)>1-\eta \tag{1}
```

are present. Hence at every positive-unit-density conductor the common unit left width is strictly greater than $`1/3`$. The new payments below cover the entire range through the first overlap of two old slots, sharp by Step 9.

More generally take **any** omitted $`q=2n-D`$ with $`(q,6)=1`$, $`n/4\le D\le n/3`$. Use $`z,P,V_n^*,S,R,T`$ from THM_UNIT_PRESSURE Step 2 at $`q`$. Then

```math
|V_n^*(q)|-n\rho(q)+B_q
\ \ge\ \tfrac12\sum_{\substack{4\mid h,\ 0<h<D/2\$q,h)=1}} (R_h+T_h),
  \qquad B_q\ge0,\quad\sum_q B_q=o(n^2). \tag{2}
```

Step 2 [pay ordinary inputs]. Consider odd $`h<D`$ coprime to $`q`$. Write

```math
a=(q-h)/2,\qquad b=(q+h)/2.
```

All tests below hold apart from $`o(n^2)`$ exceptional pairs, justified in Step 7. If $`h`$ is absent then $`2h`$ is present and at least one of each pair $`q\pm h,q\pm2h`$ with the same sign is present. Indeed $`h/n<1/3<(3-C)/2`$ and $`2q-3h>9n/4`$. Use THM_UNIT_PRESSURE Steps 2–5. Charge $`P_h+P_{2h}\ge1`$. If $`h`$ is present use $`P_h+P_a\ge1`$ whenever possible. These old slots are disjoint over $`h`$ since $`2h<2D\le n-D<a`$.

Step 3 [the obstruction]. Otherwise $`P_h=P_a=0`$. Thus $`2a,2b`$ are absent. Since $`a,b<n`$, the pure tests require a positive multiple of each. We have $`3b>9n/4`$, $`4a>9n/4`$, so $`b`$ is present and $`a`$ is absent by $`P_a=0`$. Therefore $`3a`$ is present and $`a<3n/4`$ ignoring equality. Put

```math
u=a-h=(q-3h)/2.
```

Then $`D<u<n-D`$ since $`h<D\le n/3`$ and $`h>n/2-D\ge D/2`$. The slot $`u`$ is coprime to $`q`$ and $`3\nmid u`$. One of its signs, $`q+u=3a`$, is present.

Step 4 [odd $`a`$]. Use the unshifted inverse at denominator $`Q=2q-a`$ and input $`a`$. Indeed $`(Q,a)=1`$ and $`9n/4<Q<3n`$. The only possible labels are $`a,2a,Q-a=2b,Q-2a=q-u`$. Thus $`q-u`$ is present. Charge $`P_u\ge1`$. If $`u=2h'`$ was used already by a missing odd $`h'`$, then $`u`$ itself was also present, so $`P_u\ge2`$ and both charges are valid.

Step 5 [even $`a`$]. Now $`u`$ is odd and has not been used. Pay by $`P_u`$ if possible. Otherwise $`u,q-u`$ are absent. Use $`Q=3b`$, $`X=q-u=b+h`$. Again $`9n/4<Q<3n`$, $`(Q,X)=1`$ since $`(b,h)=1`$ and $`2X=q+3h`$ is prime to three. Among $`X,2X,Q-X=q,Q-2X=u`$ only $`2X`$ can hit. Therefore $`q+3h`$ is present and

```math
D<3h\le 9n/4-q<n-D.
```

Pay by $`P_{3h}`$ if possible. These slots are odd and multiples of three, hence disjoint from every earlier slot used in this range. Both $`h\mapsto u`$ and $`h\mapsto 3h`$ are injective.

Step 6 [shifted exclusion]. If this last payment fails then $`2u=q-3h`$ is absent. Use the denominator $`u`$ with input $`4h`$, coprime since $`u`$ is odd and $`(u,h)=1`$. At the inverse fraction shifted by $`-s/(nu)`$, $`s>1/3`$ sufficiently close to $`1/3`$, a hit would give signed $`w\in\pm V_n`$ and integer $`j\ge0`$ satisfying

```math
w\equiv 4jh\bmod u,\qquad |jn-sw|\le u.
```

For $`j=0`$ only $`u,2u`$ fit in magnitude and are absent. For $`j\ge2`$ no label fits since $`2n-3n/4>u`$. For $`j=1`$ one needs $`w\ge(n-u)/s`$. But $`u+4h<3(n-u)`$ by $`4a<3n`$, and $`3u+4h=(3q-h)/2>9n/4`$. This leaves only $`2u+4h=2b`$, also absent.

Step 7 [sum and losses]. At all the auxiliary inverse tests $`(Q,X)`$ is an invertible rational linear change of $`(q,h)`$. After choosing the denominator and reducing $`X`$ modulo it there are boundedly many preimages, since all denominators are comparable to $`n`$. Away from narrow strips on the finitely many equality lines the clearance for a failing test exceeds $`1/n`$ by a fixed multiple of $`1/n`$. In Step 6 one takes $`s`$ uniformly after excluding $`4a`$ near $`3n`$. Reduced fraction spacing and bounded shifts thus give $`o(n^2)`$ failures by THM_RIGHT_CONTACT Step 7. The excluded strips cost arbitrarily small upper density. All pure and initial tests have the loss from THM_UNIT_PRESSURE Step 5. Charge every exceptional pair at most a constant, including any old input not using its designated slot. In Step 4 an old slot can only have been used by a successfully charged missing input.

The new charges avoid every multiple of four at most $`D`$. Thus for $`4\mid h<D/2`$ apply the other payments of THM_UNIT_PRESSURE Step 4 and sum the signed budget. Inclusion-exclusion errors $`O(2^{\omega(q)})`$ are absorbed in $`B_q`$. This proves (2).

Step 8 [uses THM_UNIT_PRESSURE]. For $`D/n\in[1/4,1/3]`$, take $`D/3<h<2D/5`$. The positions of $`q+h`$ fall in the interior of the left shell $`[1/24,1/4]`$ in distance below 2. Thus for $`\rho(q)>1/2`$ at least a fixed positive proportion relative to $`n`$ are present among coprime multiples of four by THM_UNIT_PRESSURE Step 7. Equation (2) excludes all but $`o(n)`$ omissions above some fixed totient threshold close to one.

The same argument covers $`D/n\in(1/3,1/3+\eta]`$ for sufficiently small absolute $`\eta`$. Discard from odd payments all $`h/n>1/3-4\eta`$, at cost $`O(\eta n+1)`$ per $`q`$. Now $`2h/n<2/3-8\eta`$, $`a/n>2/3+3\eta/2`$, and $`2q-3h>9n/4`$. In Step 3 the upper bound for $`u`$ becomes $`u/n<7/12+5\eta/2`$ since $`h/n>1/2-D/n`$. The lower bound $`u>D`$ still holds. The auxiliary $`3h`$ in Step 5 lies strictly between $`D`$ and $`2n/3`$ because $`3h/n>1/2-3\eta`$ and $`3h/n\le1/4+D/n`$. The other strict height bounds persist, allowing the same charges. The fixed lower proportion of $`q+h`$ in the shell absorbs $`O(\eta n+1)`$ and $`n(1-\rho(q))`$ for small $`\eta`$. The rest of (1) follows directly from THM_UNIT_PRESSURE, as does the projection to positive-unit-density conductors.

Step 9 [sharp overlap]. At any fixed extension of $`D/n\le1/3`$ the original slot disjointness can fail in a way that actually double spends one unit under the two local rules. Take large $`k\equiv1\bmod3`$,

```math
n=6k,\quad q=10k-3,\quad h=2k+1,\quad j=q-4h=2k-7,\qquad
V=\{j,2h,q-2h,q+h,(q-h)/2\}.
```

Both odd inputs $`h,j`$ are coprime to $`q`$ and meet THM_UNIT_PRESSURE (2)–(3). But $`P_h=P_j=P_{(q-h)/2}=P_{2j}=0`$ and $`P_{2h}=P_{(q-j)/2}=1`$. This is a local witness only. The third_boundary oracle checks 123 such pairs. The third_payments oracle checks 79,066 odd inputs, including 21,644 possible third escapes and 5,325 intersections with doubled slots.
