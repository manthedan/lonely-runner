# Wave 48A — Half-integer starts on consecutive speeds, and two displaced runners for odd k

Base `f0b26af777c6ecf874c8c5b620e8175220c8ca49`. All new proofs await independent audit.

Write $`q=k+1`$, $`[k]=\{1,\ldots,k\}`$, $`L(V;\alpha)=\max_t\min_v\|vt+\alpha_v\|`$ and $`L_{\mathrm{half}}(V)=\min_{\alpha\in\{0,1/2\}^V}L(V;\alpha)`$.
Every bound below is a lower bound $`1/q`$. On $`[k]`$ it is attained at $`\alpha=0`$, since two of the points $`0,t,\ldots,kt`$ are within $`1/q`$.

## 1. Half-integer starts on consecutive speeds, all k

**Theorem 1.** $`L_{\mathrm{half}}([k])=1/(k+1)`$ for every $`k\ge1`$.

For $`k\le4`$ this is a finite exact check (`half_consecutive` in `verify.py`). Let $`q\ge6`$ and $`\alpha_v=\varepsilon_v/2`$ with $`\varepsilon_v\in\{0,1\}`$.

**Ties.** At a time $`t`$ call $`v`$ *tied to 1* if $`\|vt\|<1/q`$, *tied to 0* if $`\|vt\|>1/2-1/q`$, and *free* otherwise.
Since $`\|x+1/2\|=1/2-\|x\|`$, all runners are at distance at least $`1/q`$ at time $`t`$ iff $`\varepsilon_v`$ equals the tie value for every tied $`v`$. Then $`t`$ *succeeds*.
Replacing $`t`$ by $`t+1/2`$ reverses the ties of odd $`v`$ and keeps those of even $`v`$. Free speeds stay free.
Assume that every time fails. We derive a contradiction.

**(H) At** $`t=1/q`$, $`q`$ **even.** The only tie is $`q/2`$ to 0, as all other $`v/q`$ are at distance at least $`1/q`$ from $`0`$ and $`1/2`$. Hence $`\varepsilon_{q/2}=1`$.

**(P) If** $`x`$ **is odd and** $`x\le q/6`$, **then** $`\varepsilon_{2x}=0`$. Take $`t=1/x+1/(3xq)`$.
A multiple $`ax<q`$ is at $`a/(3q)<1/(3x)\le1/3`$. It is tied to 1 for $`a=1,2`$ and free for $`a\ge3`$, because $`1/3\le1/2-1/q`$.
If $`x\nmid v`$, then $`v/x`$ is at distance at least $`1/(2x)`$ from $`0`$ and from $`1/2`$ ($`x`$ is odd). The remaining displacement $`v/(3xq)`$ is below $`1/(3x)`$, which leaves $`1/(6x)\ge1/q`$. So $`v`$ is free.
The ties at $`t`$ are $`\varepsilon_x=\varepsilon_{2x}=1`$, and at $`t+1/2`$ they are $`\varepsilon_x=0,\varepsilon_{2x}=1`$. Both fail, so $`\varepsilon_{2x}=0`$.

**(D) If** $`2\le y\le q/6`$ **and** $`\varepsilon_y=0`$, **then** $`\varepsilon_{2y}=0`$. Take $`t=1/(2y)+1/(3yq)`$.
A multiple $`ay<q`$ is at $`a/2+a/(3q)`$ with $`a/(3q)<1/(3y)\le1/6`$. So $`y`$ is tied to 0, $`2y`$ is tied to 1, and $`a\ge3`$ is free.
If $`y\nmid v`$, then $`v/(2y)`$ is at distance at least $`1/(2y)`$ from $`0`$ and $`1/2`$. The displacement is below $`1/(3y)`$, which leaves $`1/(6y)\ge1/q`$.
The time fails and $`\varepsilon_y=0`$, so $`\varepsilon_{2y}\ne1`$.

**Case q odd.** By (P) with $`x=1`$, $`\varepsilon_2=0`$. Let $`s=q-2`$, a unit modulo $`2q`$, let $`rs\equiv1\pmod{2q}`$ and $`t=r/(2q)`$.
A tie to 1 means $`vr\equiv0,\pm1\pmod{2q}`$. As $`0<v<q`$, this is $`v=s`$ only.
A tie to 0 means $`vr\equiv q,q\pm1\pmod{2q}`$. The first forces $`q\mid v`$. The others give $`v\equiv qs\pm s\equiv q\pm s`$, so $`v=q-s=2`$ only.
Since $`\varepsilon_2=0`$ and $`q-2`$ is odd, either $`t`$ (if $`\varepsilon_{q-2}=1`$) or $`t+1/2`$ (if $`\varepsilon_{q-2}=0`$) succeeds. Contradiction.

**Case** $`q\equiv2\pmod4`$. Now $`q/2`$ is odd, so (H) at $`1/q`$ and at $`1/q+1/2`$ gives $`\varepsilon_{q/2}=1`$ and $`\varepsilon_{q/2}=0`$. Contradiction.

**Case** $`q\equiv4\pmod8`$, so $`q\ge12`$. Put $`x=q/4`$, odd and at least 3. By (H), $`\varepsilon_{2x}=1`$.
First let $`y=q/2-1`$, which is odd, and $`t=1/y`$. As $`3y\ge q`$, the multiples of $`y`$ are $`y`$ and $`2y=q-2`$, both tied to 1.
Other speeds are at distance at least $`1/y`$ from $`0`$ and $`1/(2y)=1/(q-2)`$ from $`1/2`$, so they are free. Using $`t`$ and $`t+1/2`$ as in (P), $`\varepsilon_{q-2}=0`$.
Next choose $`r`$ with $`4r\equiv1\pmod x`$ and $`t=r/x+4/(3q^2)`$. The displacement of $`v`$ is $`4v/(3q^2)<4/(3q)`$.
The speeds $`x,2x,3x`$ are at $`1/(3q),2/(3q),1/q`$, so $`x,2x`$ are tied to 1 and $`3x`$ is free.
If $`x\nmid v`$, then $`rv/x`$ is at distance at least $`4/q`$ from $`0`$, which is enough.
From $`1/2`$ it is at distance at least $`6/q`$, which is enough, or it is at $`1/2+2/q`$ and moves away, or it is at $`1/2-2/q`$ and moves closer.
In the last case $`rv\equiv(x-1)/2`$, so $`v\equiv4rv\equiv-2\pmod x`$. It is tied only if $`4v/(3q^2)>1/q`$, that is $`v>3x`$. This leaves $`v=4x-2=q-2`$, tied to 0.
That tie is met by $`\varepsilon_{q-2}=0`$, at $`t`$ and at $`t+1/2`$. The tie of $`2x`$ is met at both, and the tie of the odd speed $`x`$ is met at one of them. Contradiction.

**Case** $`8\mid q`$. Write $`q=2^ax`$ with $`x`$ odd and $`a\ge3`$. By (H), $`\varepsilon_{q/2}=1`$.
As $`x\le q/8`$, (P) gives $`\varepsilon_{2x}=0`$. Applying (D) to $`y=2x,4x,\ldots,q/8`$ (no step if $`a=3`$) gives $`\varepsilon_{q/4}=0`$.
Take $`t=2/q+4/(3q^2)`$. The speeds $`q/4,q/2,3q/4`$ are at $`1/2+1/(3q)`$, $`2/(3q)`$, $`1/2+1/q`$ modulo one. They are tied to 0, tied to 1, and free.
For other $`v`$, $`2v/q`$ is at distance at least $`2/q`$ from $`\{0,1/2\}`$, always a multiple of $`2/q`$, and $`v`$ moves by less than $`4/(3q)`$ in the positive direction.
So $`v`$ is tied only if $`v\equiv-1\pmod{q/4}`$ and $`v>3q/4`$, that is $`v=q-1`$. This speed is odd, while $`q/4`$ and $`q/2`$ are even.
The ties of $`q/4,q/2`$ are met at $`t`$ and $`t+1/2`$, and that of $`q-1`$ at one of them. Contradiction. □

**Corollary 2.** Let $`k\ge3`$, $`\beta\in\{0,1/2\}^k`$, $`a`$ real and $`j\le k`$. Then $`L([k];\beta+ae_j)\ge1/(k+1)`$.
This is the one-defect fold $`L(V;\beta+ae_j)\ge\min(1/4,L(V;\beta),L(V;\beta+e_j/2))`$ of `THM_W39B_ONE_DEFECT_FOLD` with Theorem 1.
So a start on $`[k]`$ below $`1/(k+1)`$ has at least two runners off the 2-torsion points in every time gauge.

## 2. Two displaced runners when q is even

Let $`q\ge6`$ be even and let $`V`$ represent every nonzero residue modulo $`q`$ exactly once. Name speeds by residues.
Runners $`u\ne w`$ start at $`a,b`$ and all others at $`0`$. Write $`a\approx c`$ for $`\|a-c\|<1/q`$. The *exceptional* data are, for signs $`\sigma,\rho,\eta,\eta'`$,

- E1, $`4\mid q`$: $`u=q/2`$, $`w=\pm q/4`$, $`a\approx1/2`$, $`b\approx1/2`$.
- E2, $`4\mid q`$: $`u=q/4`$, $`w=3q/4`$, $`a\approx\sigma/4`$, $`b\approx\sigma/4`$.
- E3, $`6\mid q`$: $`u=q/6`$, $`w=5q/6`$, $`a\approx\sigma/6`$, $`b\approx\sigma/6`$.
- E4, $`6\mid q`$: $`u=\eta q/3`$, $`w=\eta'q/6`$, $`a\approx\rho\eta/3`$, $`b\approx-\rho\eta'/6`$.

**Theorem 3.** Some time $`r/q`$, $`r\in\mathbb Z`$, keeps all runners at distance at least $`1/q`$ iff the data are not exceptional (up to exchanging $`u,w`$).
In particular, if $`k\equiv1`$ or $`9\pmod{12}`$, $`k\ge9`$, then $`L\ge1/(k+1)`$ for **all** such $`V`$ and all starts of defect at most two.

*Proof.* Let $`r`$ be a unit, so $`r`$ is odd and no stationary runner is at $`0`$. Let $`m=q/\gcd(u,q)\ge2`$.
As $`r`$ runs over units, $`ru/q`$ runs over the primitive fractions of denominator $`m`$ and depends only on $`r`$ modulo $`m`$, with equal fibres.
The bad arc for $`u`$ is open of length $`2/q`$. It contains at most one primitive fraction: for $`m<q`$ the spacing is at least $`2/q`$, and for $`m=q`$ two captured points would be neighbours $`n/q,(n+1)/q`$, one with even numerator.
So $`u`$ spoils no unit, or one unit class modulo $`m`$, a proportion $`1/\varphi(m)`$. Here $`\varphi(m)=1`$ only for $`m=2`$, $`\varphi(m)=2`$ only for $`m=3,4,6`$, and otherwise $`\varphi(m)\ge4`$.
Suppose all units are spoiled. Then (A) a runner with $`m=2`$ spoils, or (B) both proportions are $`1/2`$ and the classes are complementary.

(A) Say $`u=q/2`$, $`a\approx1/2`$. Use $`r=2r'`$ with $`r'`$ a unit modulo $`q/2`$. Then $`rx\equiv0`$ only for $`x=u`$, and $`u`$ is at $`a`$, far from $`0`$.
The runner $`w`$ visits all primitive fractions of denominator $`m'`$, its order modulo $`q/2`$, with $`2\le m'\le q/2`$. The bad arc contains at most one of them. So some $`r`$ works unless $`\varphi(m')=1`$, that is $`w=\pm q/4`$, and $`w`$, now at $`b+1/2`$, is too close. This is E1.

(B) If the orders are $`\{3,4\}`$ or $`\{4,6\}`$, then $`12\mid q`$, and by CRT some unit avoids both classes.
Orders $`\{3,3\}`$: $`a,b\approx\pm1/3`$. At $`r=3`$ only $`u,w`$ have $`3x\equiv0`$. They are at $`a,b`$, at distance above $`1/3-1/q\ge1/q`$. So $`r=3`$ works.
Orders $`\{4,4\}`$, $`\{6,6\}`$, $`\{3,6\}`$: the two runners spoil opposite classes $`r\equiv\pm1`$ modulo 4 or 6, which is E2, E3, E4.

Conversely let the data be exceptional. In E1 odd $`r`$ puts $`u`$ at $`a+1/2`$, $`r\equiv2\pmod4`$ puts $`w`$ at $`b+1/2`$, and $`4\mid r`$ puts the stationary runner $`-w`$ at $`0`$.
In E2, E3, E4 even $`r`$ puts the stationary runner $`q/2`$ at $`0`$, and units of the modulus 4 or 6 are spoiled as in (B). For $`r\equiv3\pmod6`$ a stationary runner $`\pm q/3`$ is at $`0`$.
Finally E1–E4 need $`4\mid q`$ or $`6\mid q`$. Neither holds for $`q\equiv2,10\pmod{12}`$. □

## 3. Two displaced runners on consecutive speeds

**Theorem 4.** For every $`k\ge5`$, every start on $`[k]`$ of defect at most two has $`L\ge1/(k+1)`$. So the minimum over these starts is exactly $`1/(k+1)`$.

*Proof.* Even $`k`$ is `THM_W44D_RESIDUE`, and $`k=5`$ is in `THM_W44D_BOX`. Let $`q\ge8`$ be even. By Theorem 3 only E1–E4 remain, with $`q\ge12`$ in E3 and E4.

**(R)** If $`s\in[k]`$, $`2s\ge q`$ and $`\gcd(r,s)=1`$, then at $`t=r/s`$ every $`v\ne s`$ in $`[k]`$ is at distance at least $`1/s>1/q`$, since $`s\nmid v`$.
Below, distances of displaced runners use the error $`1/q`$ in $`\approx`$.

- E1, $`w=3q/4`$: $`t=r/w`$, $`r=\pm1`$. Runner $`w`$ is at $`b`$. With $`a=1/2+a'`$, $`u`$ is at $`2r/3+a\equiv r/6+a'`$. Choose $`ra'\ge0`$. The distance is $`1/6+|a'|\ge1/q`$.
- E1, $`w=q/4`$: $`t=4/q+4/(3q^2)`$. Runner $`3q/4`$ is at $`1/q`$. Runners $`w,u`$ are at $`b+1/(3q)`$, $`a+2/(3q)`$, at distance above $`1/2-5/(3q)\ge1/q`$. Other $`v`$ are at distance above $`4/q-4/(3q)`$.
- E2: $`t=\sigma/w`$ with $`w=3q/4`$. Runner $`w`$ is at $`b`$, distance above $`1/4-1/q\ge1/q`$. Runner $`u`$ is within $`1/q`$ of $`7\sigma/12`$, distance above $`5/12-1/q`$.
- E3: $`t=\sigma/w`$ with $`w=5q/6`$. Runner $`w`$ is at $`b`$, distance above $`1/6-1/q\ge1/q`$. Runner $`u`$ is within $`1/q`$ of $`11\sigma/30`$.
- E4, $`w=5q/6`$: $`t=\rho/w`$. Runner $`w`$ is at $`b`$. Runner $`u`$ is within $`1/q`$ of $`11\rho/15`$ if $`u=q/3`$ and of $`7\rho/15`$ if $`u=2q/3`$, distance above $`4/15-1/q\ge1/q`$.
- E4, $`w=q/6`$, $`u=2q/3`$: $`t=-\rho/u`$. Runner $`u`$ is at $`a`$, distance above $`1/3-1/q`$. Runner $`w`$ is within $`1/q`$ of $`-5\rho/12`$.
- E4, $`w=q/6`$, $`u=q/3`$: with $`\tau=-\rho`$ take $`t=6/q+2\tau/q^2`$. Runners $`q/2,2q/3,5q/6`$ are at $`\tau/q,4\tau/(3q),5\tau/(3q)`$. Runner $`w`$ is at $`b+\tau/(3q)`$ with $`b\approx\tau/6`$, distance above $`1/6-2/(3q)\ge1/q`$. Runner $`u`$ is at distance above $`1/3-5/(3q)\ge1/q`$. Other $`v`$ are at distance above $`6/q-2/q`$. □

**Proposition 5 (bounded spread).** Let $`k\ge13`$ be odd and let $`V`$ represent every nonzero residue modulo $`q`$ once.
Suppose $`\max V\le3v`$ for every $`v\in V`$ whose order modulo $`q`$ divides 4 or 6, for example $`\max V\le3\min V`$. Then every start of defect at most two has $`L\ge1/q`$.

*Proof.* Only E1–E4 matter, so $`q\ge16`$ in E1, E2 and $`q\ge18`$ in E3, E4. Let $`n=4`$ in E1, E2 and $`n=6`$ in E3, E4, so $`n\mid q`$.
Let $`z`$ be the least stationary speed with $`nz\equiv0\pmod q`$. It exists, and $`\max V\le3z`$. Take $`t=n/q+\tau/(qz)`$ with a sign $`\tau`$. Every runner is displaced by at most $`3/q`$ from its place at $`n/q`$.
Stationary runners at $`0`$ at time $`n/q`$ move to distance between $`1/q`$ and $`3/q`$. The other stationary runners start at distance at least $`n/q\ge4/q`$ and keep $`1/q`$.
The runners $`u,w`$ start from $`a,b`$ and move in the direction $`\tau`$. In E1 either sign works, as $`1/2-1/q-3/q\ge1/q`$. In E2 and E3 take $`\tau=\sigma`$, so both stay between $`1/6-1/q\ge1/q`$ and $`1/4+4/q\le1-1/q`$ on the side $`\sigma`$.
In E4 let $`\tau`$ be the sign of $`b\approx\pm1/6`$, which is then good as before. For $`a\approx\pm1/3`$ the distance is above $`1/3-4/q\ge1/q`$ in both directions, because $`q\ge18`$. □

## 4. Three classes of arbitrary speeds

**Proposition 6.** Let $`V`$ be any set of $`k`$ distinct positive integer speeds.

(a) If $`k\equiv1\pmod4`$, no speed is divisible by $`q`$, and at most one speed is $`\equiv q/2\pmod q`$, then $`L_{\mathrm{half}}(V)\ge1/q`$. This contains all complete systems of nonzero residues.
(b) If $`k\ge5`$, no speed is divisible by 6, and at most one speed is divisible by 3, then $`L_{\mathrm{half}}(V)\ge1/6\ge1/(k+1)`$.
(c) If $`k=5`$ and some odd prime $`p`$ divides exactly three of the speeds, then $`L(V;\alpha)\ge1/6`$ for **every** start $`\alpha`$.

*Proof.* (a) At $`t=1/q`$ the only tie is the speed $`w\equiv q/2`$, if present, to 0. It is odd since $`q`$ is even and $`q/2`$ odd. So $`t`$ or $`t+1/2`$ succeeds.
(b) At $`t=1/3`$ and $`t=5/6`$ a speed prime to 3 is at distance $`1/3`$ or $`1/6`$ for either half start. An odd multiple of 3 is at $`\varepsilon/2`$ and at $`(\varepsilon+1)/2`$, so it is at distance $`1/2`$ at one of the two times.
(c) Let $`W`$ be the three multiples of $`p`$. By `THM_W31A_FOURIER_ISOLATION`, $`L(W;\alpha)>1/6`$, say at $`t_0`$. The times $`t_0+j/p`$, $`0\le j<p`$, leave $`W`$ in place.
Each of the other two runners visits a full coset of $`p^{-1}\mathbb Z`$. An open arc of length $`1/3`$ contains at most $`\lceil p/3\rceil`$ of its points, and $`2\lceil p/3\rceil<p`$ for $`p=3,5`$ and for $`p\ge7`$ by $`2(p+2)/3<p`$. So some $`j`$ is good for both. □

## 5. What stays open

Theorem 3 is a sharp limit of the times $`r/q`$. For general $`V`$ in E1–E4 outside Theorem 4 and Proposition 5 other times are needed, and they depend on $`V`$ and not only on its residues. No failing $`V`$ is known, and nonexistence is not claimed.
A floating-point search outside the replay found none for $`k=5`$ with speeds up to 53 or $`k=7`$ with speeds up to 31 (evidence only).
A start on $`[k]`$ of defect at most two never fails for $`k\ge5`$, while $`L_{\mathrm{shift}}([5])\le15/94<1/6`$. So a failing start on $`[k]`$ has defect at least three.
Proposition 6 restricts a failing five-set but does not settle all five-sets. Single half defects for arbitrary $`V`$ and the value of $`\liminf_kk\inf_VL_{\mathrm{shift}}(V)`$ are not advanced.
