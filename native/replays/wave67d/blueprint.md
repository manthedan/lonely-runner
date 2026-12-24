# Wave 67D · Moving the protected window

**Step 1 [definitions, OBJ_W67D_WINDOW].**
Let $`V`$ be a set of $`k\ge4`$ positive integers, $`n=k+1`$, $`\delta=1/n`$, $`2\le q<n/2`$ integral, $`U_q=(\mathbb Z/q)^\times`$ with representatives in $`[1,q-1]`$ and $`\phi(q)=|U_q|`$.
Use distance to integers $`\|\cdot\|`$, $`L(V)=\max_t\min_{v\in V}\|vt\|`$ and $`p_n(V)`$ the measure on the unit circle with minimum strictly above $`\delta`$.
Let $`V_q=V\cap q\mathbb Z`$, $`G=\{u:\|vu\|\ge\delta\ (v\in V_q)\}`$ and $`G^>`$ its strict version. Empty constraints are automatic.
For $`a\in U_q`$ put $`t_a=a/q+u`$ and let $`N_a(u)`$ count speeds outside $`V_q`$ with $`\|vt_a\|<\delta`$. Write $`E_q=\sum_a N_a/\phi(q)`$, $`F_q(I)=\int_{I\cap G} E_q/|I\cap G|`$ when the denominator is positive.
This is the Wave 66D sum. For $`g=\gcd(v,q)`$, $`av/g`$ is uniform on units modulo $`q/g`$ by reduction of units (lift separately on prime powers). At most one such residue hits since $`2\delta<1/q`$. Boundary changes affect only null sets.

**Step 2 [uses 1, exact prefix test].**
For $`I=[0,T]`$ both integrals (numerator and denominator) are continuous piecewise affine in $`T`$. On a period, cut at 0, 1 and every $`(i-av/q\pm\delta)/v`$ in range for integers $`i`$, all $`v,a`$.
The quotient on each piece is monotone or constant wherever defined, including a constant on the first piece of positive mass. A prefix longer than a period combines full periods and a remainder by denominator weights. Thus if $`|G\cap[0,1]|>0`$, the infimum is a minimum over the positive-mass cut endpoints.
The replay scales by $`nq\operatorname{lcm}(V)`$, merges simultaneous events and sums exact lengths with multiplicity on every protected piece.

## BARRIER_W67D_PREFIX

**Step 3 [uses 1–2, EX_W67D_PRIME_PREFIX].**
Take $`k=12`$, $`A=\{4,5,6\}`$, $`V=A\cup B`$. For the original $`B=\{1733,1747,1759,1783,1831,1867,1877,1879,1889\}`$ the first protected interval at $`q=2`$ through $`T=1/52+1/181688`$ is $`[1/52,T]`$. The replay checks $`E_2=0`$ there, including endpoints.
Instead take $`B=\{1877,1987,2153,2213,2311,2551,2719,2897,3187\}`$. Both tails consist of primes in $`[k^3,2k^3]`$ and give clearance at least $`1/4`$ at $`1/12`$.
For the second tail the exact minimum over all prefixes and all five moduli is $`196754020007506184584/161689645981462706231>1`$ at $`q=3,T=946/73203`$. Step 2 and the integer sweep certify the continuum claim.

**Step 4 [uses 1–2, EX_W67D_LINEAR_PREFIX].**
Now take any prime $`n\ge2^{40}`$ and $`V=[2,n]\cap\mathbb Z`$, primitive of height $`k+1`$. At $`1/(n+2)`$ the clearance is $`2/(n+2)>1/n`$.
On $`G`$ consider the unnormalized excess $`\sum_{a\in U_q}(N_a-1)`$, extended by zero off $`G`$. Almost everywhere, the speeds $`1,\ldots,n-1`$ have a hit at every $`t_a`$ by a gap below $`1/n`$ among the $`n`$ points $`jt_a`$, $`0\le j<n`$ (equal spacing is exceptional).
Hence a summand can be negative only (up to a null set) when $`\|t_a\|<1/n`$. In each block $`[\ell/q,(\ell+1)/q]`$, only the first and last $`1/n`$ can lose, each by at most one unit per point, since the shifts are spaced by $`1/q`$. The first block cannot lose at its start.
Just right of $`u=1/(nq)`$ the protected set first opens, since $`q\in V`$ and every multiple clears there on the right. Each $`v=n-q,\ldots,n`$ coprime to $`q`$ hits for $`av\equiv-1\pmod q`$ there (the lower endpoint enters from equality). This gives $`\phi(q)+1`$ hits since $`n`$ is prime.

**Step 5 [elementary count for 6–7].**
For the same $`n`$, in any real interval of length at least $`n/20`$, forbidding one class for each prime dividing $`1\le m\le n^2`$ leaves at least $`P=n/(40(1+2\log_2 n))`$ integers.
Indeed inclusion-exclusion and CRT give main term length times $`\prod_{p\mid m}(1-1/p)\ge1/(1+\omega(m))`$ by ordering primes ($`p_i\ge i+1`$), with error at most $`2^{\omega(m)}\le64m^{1/4}\le64\sqrt n`$ by separating the six primes below 16.
Here $`\omega(m)\le2\log_2 n`$ and $`\sqrt n>2560(1+2\log_2 n)`$ at $`2^{40}`$ and thereafter by growth (the ratio increases by differentiation). Thus $`P>64\sqrt n`$.

**Step 6 [uses 4–5, surplus for each block when $`q\ge3`$].**
Choose $`2n/5\le v\le9n/20`$ coprime to $`q`$, then $`v/8\le j\le v/4`$ coprime to $`v`$ with $`\gcd(j+\ell v,q)=1`$. Step 5 gives at least $`P^2`$ pairs, using $`m=q`$ then $`m=vq`$.
Set $`a\equiv-\ell-jv^{-1}\pmod q`$, $`u=\ell/q+j/(qv)`$. Then $`a`$ is a unit and $`t_a`$ has reduced denominator $`v`$, since $`t_a=(v(\ell+a)+j)/(qv)`$, $`q\mid v(\ell+a)+j`$ and $`\gcd(v(\ell+a)+j,v)=1`$.
Throughout radius $`1/(4nv)`$ about this center, $`v,2v`$ both hit and neither is protected. No protected speed is a multiple of $`v`$ since $`qv>n`$. Protected distances stay at least $`1/v-1/(4v)>1/n`$.
For fixed $`a`$ these intervals are disjoint by reduced-fraction separation $`1/(vv')`$ (the center determines $`v,j`$). They lie inside the block before its final $`1/n`$ since the offset is between $`1/(8q)`$ and $`1/(4q)`$. Thus positive parts of the individual summands contribute at least $`P^2/n^2>2/n`$ before that final strip.

**Step 7 [uses 4–5, parity surplus].**
For $`q=2`$ take even $`5n/4\le s\le4n/3`$ (at least $`n/24-1>P`$ choices) and $`s/3\le v\le5s/12`$ coprime to $`s`$ (at least $`P`$ choices). Choose $`r\equiv\pm v^{-1}\pmod s`$ in $`(s/2,s)`$.
At $`t_1=r/s`$ the odd speeds $`v,s-v\in[2,n]`$ have distance $`1/s`$, and all even speeds have distance at least $`2/s`$. These hits and protections persist throughout radius $`1/(10n^2)`$ since phase changes are at most $`1/(10n)`$.
The centers are distinct (only one inverse up to sign is below $`s/2`$) and separated by at least $`9/(16n^2)`$. Since $`s/2+1\le r\le s-2`$, the intervals lie in $`1/2<t_1<1-1/n`$. This gives surplus $`P^2/(5n^2)>2/n`$ before the first loss. Only the two strips around $`u=1/2`$ can lose on the period.

**Step 8 [uses 2, 4–7].**
For $`q\ge3`$ each block earns more than $`2/n`$ before its last strip, paying both that strip and the next initial strip. Thus every prefix of positive protected mass has strictly positive excess, including early prefixes by Step 4. Step 7 pays both strips for $`q=2`$.
By Step 2 the infimum is strictly above one simultaneously for all moduli. The replay also verifies this for $`n=19,31,37`$. Together with Step 3 this proves the barrier.

## THM_W67D_JOINED_WINDOWS

**Step 9 [uses 1, conditional integration].**
For any interval $`I`$ of length $`0<\eta\le1/q`$, the unit translates are disjoint up to endpoints. The union bound gives $`p_n(V)\ge\phi(q)\int_{G\cap I}(1-E_q)`$.
Conversely, if $`L(V)>\delta`$, the strict witness has an open neighborhood, so some translated window at $`q=2`$ lies in $`G^>`$ with $`E_2=0`$ throughout. Thus unrestricted window search at 2 alone is equivalent to strict LRC.
For every Wave 66D base $`A=(\lfloor k/4\rfloor,\lfloor k/2\rfloor]`$ with $`k\ge12`$ and arbitrary odd tail, take $`d=4\lfloor k/4\rfloor>\max A`$. The time $`1/2+1/d`$ has reduced denominator $`d`$ missing from all speeds. The window centered at $`u=1/d`$ of radius $`(1/d-1/n)/(2\max V)`$ gives strict protection and zero cost. This includes both tails of Step 3.

**Step 10 [uses 1, OBJ_W67D_RESIDUE_GAP].**
Partition $`V=A\sqcup B\sqcup Z`$. Fix positive integers $`R,D`$ with $`qR\mid D`$, reals $`M>0`$, $`0<X<Y`$ and put $`w=D/n`$, $`I=\{(1+x/M)/D:X\le x\le Y\}`$, $`\eta=(Y-X)/(DM)\le1/q`$.
Require for each $`v\in A`$ that $`v\max I<1/q-\delta`$ if $`q\nmid v`$, and $`v>w,\ v\max I<1-\delta`$ otherwise. All base speeds then clear strictly for every unit shift by the triangle inequality or direct multiplication.
For each $`b\in B`$ require that no integer $`j\in[Xb/M-w,Yb/M+w]`$ has $`\gcd(j,R)=\gcd(b,R)`$.
Indeed a hit including equality would give $`|bx/M-j|\le w`$ with $`j=Dm-b(1+aD/q)\equiv-b\pmod R`$ for some integer $`m`$. This proves simultaneous strict clearance of the band throughout the interval.

**Step 11 [uses 9–10, optional outsiders].**
If $`Z=\varnothing`$ then $`I\subset G^>`$ and $`E_q=0`$ identically. Generally put $`c=2\delta\sum_{z\in Z}(1+1/(z\eta))`$. Each outsider costs at most $`2\delta(\eta+1/z)`$ per translate by full periods and a remainder. Subtract the protected outsiders from window length and integrate the others over all of $`I`$ to obtain
$`\int_{G\cap I}(1-E_q)\ge\eta(1-c)`$. Thus $`c<1`$ gives $`F_q(I)\le c`$ and $`p_n(V)\ge\phi(q)\eta(1-c)`$.
For example, $`A=\{4,5,6\}`$, $`B=\{257,263\}\cup36[7,13]`$, $`Z=\varnothing`$ covers every denominator through 13 by divisibility. At $`q=2,D=12,R=6,M=252,X=2,Y=101/50`$ only $`j=2,3,4`$ can occur and none passes the gcd test. The window has length $`1/151200`$.

**Step 12 [uses 10–11, uniform rough bands].**
Take integers $`Q,C\ge2`$, $`H=(C+1)(Q+3)`$, $`R=\operatorname{lcm}(1,\ldots,H)`$, $`n\ge4R^2`$, $`M\ge n`$. Let $`B\subset[M,CM]`$ with each $`\gcd(b,R)`$ either 1 or at least $`H`$. This permits primes above $`H`$, rough composites and arbitrary multiples of $`R`$ together.
Use $`X=Q+5/2,Y=Q+3`$. Whenever $`D\le(Q+1)n`$, the integers in Step 10 lie between 2 and $`H-2`$ and equal their own gcd with $`R`$. For every $`2\le q\le Q`$ take either regime below.
1. If $`A\subset[1,n-R-2Q-4]`$, take $`D=qR\lfloor(n-1)/R\rfloor`$. Then $`w<q`$, $`D/q\ge n-R`$ and $`v(1+Y/M)\le n-R-Q-1<D/q-w`$ for every base speed.
2. If $`A\subset[Q+2,n-1]`$, take the **same** $`D=R^2\lfloor (Q+1)n/R^2\rfloor`$ for all $`q`$. Then $`qR\mid D`$, $`Q+3/4<w\le Q+1`$, $`v>w`$ and $`v(1+Y/M)<n+Q+3<D/q-w`$, since $`3n/(4Q)>2Q+4`$.
All offsets lie in $`(0,2/n)`$, so the translates even across distinct moduli are disjoint by separation $`1/Q^2`$. For $`Z=\varnothing`$ this gives $`p_n(V)\ge\sum_{q=2}^Q\phi(q)/(2D_q M)`$ with $`D_q`$ as chosen. Step 11 also applies separately with outsiders.

**Step 13 [uses 12, growth and occupied denominators].**
Writing $`R_h=\operatorname{lcm}(1,\ldots,h)`$, the quotient $`R_h/R_{\lceil h/2\rceil}`$ divides $`\binom h{\lfloor h/2\rfloor}`$ since each new prime power exceeds both halves and contributes a carry in the factorial valuations, at most one new power per prime.
Thus $`R_h\le4^h`$ by induction, using $`2^h`$ for even $`h`$ and $`2^{h-1}`$ for odd $`h>1`$ by the two equal central terms. In particular $`4\cdot16^H\le n`$ suffices, allowing logarithmic band ratio at fixed $`Q`$.
For an explicit cubic-height family take $`Q=C=2`$, the Step 9 base, $`s=\lfloor n/2\rfloor+1`$, $`M=k^3`$, $`f=R\lceil M/(Rs)\rceil`$. Include $`f[s,n]`$ in the tail and fill to size $`k`$ with $`fs+Ri+1`$ for consecutive $`i`$ starting at zero.
The base and required tail use at most $`\lfloor k/2\rfloor-\lfloor k/4\rfloor+\lceil n/2\rceil \le k+1-\lfloor k/4\rfloor < k`$ slots. Here $`fs\ge M`$, $`fn<Mn/s+Rn\le2M`$ since $`2s-n\ge1`$ and $`Rns<M`$. The fillers lie below $`M+Rs+Rk+1<2M`$ and are coprime to $`R`$. Every positive integer through $`n`$ has a multiple in $`[s,n]`$ by doubling. Step 12 applies despite full denominator occupancy.

**Step 14 [uses 3, 8–13, OPEN_W67D_MIXED_BAND].**
Can one remove the gcd restriction in Step 12 for $`Q=C=2`$, $`Z=\varnothing`$, the Step 9 base, and $`k^3\le M\le k^4`$? Can one still force strict clearance on a translated window when all denominators through $`n`$ occur? The prefix obstruction alone says nothing about this shifted question.
