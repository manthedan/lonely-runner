# Wave 62I · Reflections, weighted divisors and the second-moment threshold

**Step 1 [scope].** Take a set of integers \(S\subset[0,M)\), \(|S|=k\to\infty\), \(M\le2k^2\). At cut \(0\le b<M\) lift \(S-b\) to \(V_b\subset[1,M]\), including \(M\) for zero. Write \(L(V)=\max_t\min_{v\in V}\|tv\|\) with nearest-integer distance.
Ordinary Sidon means distinct nonzero ordered integer differences. Perfect means each nonzero modular difference occurs exactly once, so \(M=k^2-k+1\).
This includes every unit dilation of every Singer line. Indeed the trace kernel in the cubic extension over the field of order \(k-1\) is a projective line. In the cyclic multiplicative quotient by scalars, a nonscalar takes it to another line by nondegeneracy of the trace pairing. Their unique intersection gives the difference assertion.
Use \(I(Q)=[6Q/5,19Q/10]\), \(\mathcal P(Q)\) its primes, \(n=|\mathcal P(Q)|\), and \(Q=kR,\ 1\le R\le\log k\). A denominator blocks by divisibility if it divides some speed.

**Step 2 [elementary prime counts].** We use \(n\asymp Q/\log Q\). To see this, put \(\psi(x)=\sum_{p^a\le x}\log p\) over primes and positive powers and \(F(x)=\log(\lfloor x\rfloor!)\).
The combination \(A(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30)\) lies between \(\psi(x)-\psi(x/6)\) and \(\psi(x)\). In the factorial valuation formula the coefficient at \(p^a\) is \(j-\lfloor j/2\rfloor-\lfloor j/3\rfloor-\lfloor j/5\rfloor+\lfloor j/30\rfloor\) for \(j=\lfloor x/p^a\rfloor\).
It is periodic modulo 30, taking value one at \(1,2,3,4,5,7,8,9,11,13,14,17,19,23,29\) and zero elsewhere.
Integral comparison gives \(A(x)=cx+O(\log(2x))\) for \(x\ge1\), \(c=\log(2)/2+\log(3)/3+\log(5)/5-\log(30)/30>0\). Iteration gives \(cx+o(x)\le\psi(x)\le6cx/5+o(x)\). Higher powers cost \(O(\sqrt x\log^2 x)\), proving the count.

## BARRIER_W62I_DESIGN

**Step 3 [uses 1–2, exact relaxation].** For perfect \(S\), the uniform cut indicators \(X_v=\mathbf1_{v\in V_b}\) have means \(k/M\) and off-diagonal products of mean \(1/M=k(k-1)/(M(M-1))\) by the difference property.
Relax to any random \(k\)-subset with these same individual and pair probabilities. For \(n\le k\) the largest probability of blocking every prime in \(\mathcal P(Q)\) is
\[
 \asymp \frac{k}{Qn}.
\]
Thus even all these pair statistics permit the equivalent of \(\asymp k\log k/R^2\) cuts after multiplying probabilities by \(M\). This is a relaxation, with no claim of realizability by translates. If \(n>k\) full blocking is impossible since the windows of multiples are disjoint.

**Step 4 [uses 3, upper and equal bins].** For any union of \(D\) sites its count \(T\) has mean \(u=kD/M\) and variance \(\sigma^2=u(1-D/M)(M-k)/(M-1)\) by summation.
Since distinct band primes have product greater than \(M\) in the perfect case, for the full multiple windows \(D=\sum_p\lfloor M/p\rfloor\), \(u\le5n/(6R)\). Blocking all requires \(T\ge n\), giving the upper bound by Chebyshev. The same bound holds for blocking at least \(9n/10\).
Now keep exactly \(w=\lfloor M/(19Q/10)\rfloor\) sites in each window and recalculate with \(D=nw\). Then \(u\asymp n/R\to\infty\), \(n-u\asymp n\), \(D/M=o(1)\), \(\sigma^2\sim u\).
For \(a=\lfloor u-\sigma^2/(n-u)\rfloor\) we have \(0\le a<a+1<n\) eventually. The polynomial \((T-a)(T-a-1)/((n-a)(n-a-1))\) majorizes \(\mathbf1_{T\ge n}\) on integers. Its expectation is
\[
 \rho=\frac{\sigma^2+(u-a)(u-a-1)}{(n-a)(n-a-1)}\sim\frac{\sigma^2}{(n-u)^2}.
\]
This count bound is exact. Give \(n,a+1,a\) masses \(\rho,u-a-(n-a)\rho,1-\rho-(u-a-(n-a)\rho)\). They match both moments by the polynomial identity. The last two are nonnegative since \((u-a-1)(n-u)\le\sigma^2\le(u-a)(n-u)\).

**Step 5 [uses 4, joint realization].** Conditional on \(T\), sample uniformly and independently inside and outside the union with sizes \(T,k-T\). Feasibility follows from \(D\ge n,\ M-D\ge k\). The required individual and pair probabilities follow since conditional inclusion probabilities have degree at most two in \(T\), whose moments match uniform sampling.
At \(T=n\) replace the inside law by a mixture. Either take one per bin or fill bins successively to capacity \(w\) with a possible remainder. Uniformly permute bins and independently permute each bin.
For uniform sampling the expected number of ordered same-bin pairs is \(n(n-1)(w-1)/(nw-1)\). Divide this by the packed count \(\lfloor n/w\rfloor w(w-1)+(n\bmod w)((n\bmod w)-1)\) to obtain the packing probability.
It is \(o(1)\) since the numerator is at most \(n\) and the denominator is \(\gg n\min(n,w)\). Symmetry now matches both types of pairs and the singles. Thus all bins are hit with probability at least \((1-o(1))\rho\), asymptotically sharp for the equal bins. This proves Step 3.

**Step 6 [uses 1, actual obstructions].** For unrestricted sets, \(10\mid k,\ M=k^2,\ S=[6k/5,6k/5+k-1]\) in integers gives every \(d\in I(k)\) as a speed at all \(0\le b<k/4\) since \(b+d\in S\). Thus a universal sublinear bound here is false.
Even for perfect sets, absence of a multiple at a wider prime need not suffice. The order-five Singer lift \(\{6,8,9,14,26,30\}\) has no multiple of 31, but every nonzero numerator modulo 31 sends some speed to a signed residue of magnitude at most 5, as checked in Step 20.

## THM_W62I_CUTS

**Step 7 [uses 1, smoothing across two sides].** Suppose \(S\) is ordinary Sidon with \(M\le(1+\eta)k^2\), \(k^{-1/8}\le\eta\le1/2\). Fix a cut \(b_0\). Write \(y(x)=x+M\mathbf1_{x\le b_0}\), \(N(r)=\#\{x\in S:y(x)\equiv r\bmod d\}\) for an integer \(d\in I(k)\).
For a set of \(t\) distinct residues \(Z\) modulo \(d\), put \(C(r)=\sum_{z\in Z}N(z-r)\). Then
\[
 \sum_{r\bmod d}(C(r)-tk/d)^2\ll k(\eta t^2+t/\eta).
\]
Indeed set \(W=\lfloor\eta M\rfloor\), noting \(M\ge1+k(k-1)/2\). At each \(r\), deposit an interval of \(W\) consecutive integers starting at \(x\) for each contributing pair \((z,x)\), tagging by the side of the cut. The two tagged supports together have size at most \(M+2W\).
By Cauchy the total squared counts are at least \(W^2\sum_r C(r)^2/(M+2W)\). Identical pairs contribute \(tkW\). For fixed \(z,z'\), other overlaps on the same side have distinct nonzero differences \(x-x'\equiv z-z'\bmod d\).
Their total is at most \(W^2/d+W\), by summing \((W-|h|)_+\) on this progression, or counting matching pairs of offsets in two length-\(W\) intervals. Combining, then subtracting \(t^2k^2/d\), proves the bound.

**Step 8 [uses 7, reflection with units].** Put \(\lambda=k/d,\ H=\{r:N(r)=0\}\), \(U\) the units modulo \(d\). For center \(z\) let \(G(z)\) count \(u\in U\) with \(z\pm u\in H\). This ignores the central residue. For \(t\) centers \(Z\) with distinct doubles,
\[
 \frac1t\sum_{z\in Z}G(z)\ \ge\ (1-\lambda)^2\varphi(d)
 -O\left(2^{\omega(d)} k\sqrt{\eta+1/(\eta t)}\right),
\]
where \(\omega\) counts distinct prime factors. Indeed sum \(\mathbf1_H(r)(1-N(2z-r))\) over \(r-z\in U\) and \(z\in Z\) for a lower bound.
Replacing \(N\) by \(\lambda\) costs at most the displayed error times \(t\). Expand the unit restriction by inclusion-exclusion over squarefree \(e\mid d\). For each \(e\) group centers into \(Z_c\) by \(z\equiv c\bmod e\) and sum only over \(r\equiv c\bmod e\).
Cauchy over the \(d\) residues and Step 7 on \(2Z_c\) bound this error for one \(e\) by \(O(\sqrt{dk\sum_c(\eta |Z_c|^2+|Z_c|/\eta)})\). Finally \(\sum_{(z,u)\in Z\times U}\mathbf1_H(z+u)\) is at least \(t\varphi(d)-\sum_{Z\times U}N(z+u)\). Apply Step 7 with \(r=-u\) and Cauchy to replace the latter sum by \(t\lambda\varphi(d)\) within the same error. This proves the inequality.

**Step 9 [uses 7–8, moving centers].** At each actual cut use its own list and center \(z=b\bmod d\). Call \(d\) poor there if \(G(z)<\varphi(d)/100\). Each counted step gives the distinct numerator \(u^{-1}\bmod d\), clearing \(1/k\) strictly on all speeds except multiples of \(d\). Indeed the forbidden signed residues are exactly \(0,\pm1\).
Partition cuts by \(\lfloor |S\cap[0,b]|/(\eta k)\rfloor\). Freezing at the first cut of each block changes fewer than \(\eta k\) entries, increasing \(G\) by at most \(2\eta k\). In each block extract distinct centers, keeping at least half with distinct doubles.
For \(M\le(1+o(1))k^2\) and prime \(d\), take \(\eta\) sufficiently small constant then \(t\) sufficiently large constant in Step 8. Since \((1-\lambda)^2\ge1/36\), only \(O(1)\) residue classes of cuts can be poor per prime, over all blocks.
For \(M\le(1+k^{-1/3})k^2\), take \(\eta=k^{-1/8}\), \(t=\lceil k^{1/4}\rceil\). Uniformly \(2^{\omega(d)},d/\varphi(d)\le\tau(d)=k^{o(1)}\) with \(\tau\) the divisor count. Indeed \(a+1\le p^{\epsilon a}\) for large primes and the ratio is bounded for each small prime, for every fixed \(\epsilon>0\). Thus only \(O(k^{3/8})\) classes can be poor per integer \(d\).

**Step 10 [uses 2,9, exceptional cuts].** For primes in \(I(k)\), outside \(O_\epsilon(1)\) cuts at the first height, at most \(\epsilon n\) primes are poor, for fixed \(\epsilon>0\) and \(Q=k\).
Otherwise take a sufficiently large constant \(T\) of offending cuts. The total poor incidences are at most \(O(n)+O(T^2)\), counting one per class then coincident pairs. A nonzero cut difference has at most two such prime divisors. This contradicts \(T\epsilon n\) by choosing \(T\) first.
At the second height \(M\le(1+k^{-1/3})k^2\), outside \(O(\sqrt k)\) cuts, at most \(k^{15/16}\) integers in \(I(k)\) are poor. Indeed for \(T=\lceil\sqrt k\rceil\) the same upper bound is \(O(k^{11/8})+T^2 k^{o(1)}<Tk^{15/16}\) by the divisor estimate.

**Step 11 [uses 2, weights].** Put \(f_z(m)=z^{\Omega(m)}\) where \(\Omega\) counts prime factors with repetition, \(z=1/2,1/4\). For \(X\ge2\),
\[
 \sum_{m\le X} f_z(m)/m\asymp(\log X)^z,\qquad
 \sum_{m\le X} f_z(m)\ll X(\log X)^{z-1}.
\]
For the first upper bound use the Euler product up to \(X\). Indeed \(\sum_{p\le X}(\log p)/p=\log X+O(1)\) by expanding \(\log(\lfloor X\rfloor!)\), with rounding cost \(O(\psi(X))\) and higher powers costing \(O(X)\). Partial summation gives \(\sum_{p\le X}1/p=\log\log X+O(1)\), so the product is \(\asymp(\log X)^z\).
For the lower bound truncate the primes at \(X^{1/4}\). Under normalized product weights the mean of \(\log m\) is \(\sum_{p\le X^{1/4}}z\log p/(p-z)\le(\log X)/2\) eventually, so at least half the mass remains.
For the second bound insert \(\log m=\sum_{p^a\mid m}\log p\), interchange sums and use complete multiplicativity and Step 2 to get \(O(X\sum_{j\le X} f_z(j)/j)\) for the logarithmically weighted sum. Split at \(\sqrt X\).

**Step 12 [uses 2,11, divisor energy].** Write \(f=f_{1/2}\), \(A_Q=\sum_{d\in I(Q)}f(d)\asymp Q/\sqrt{\log Q}\). For the lower bound count \(d=mp\) with \(m\le Q^{1/3}\), \(p\in\mathcal P(Q/m)\). The large prime is unique, so Steps 2 and 11 suffice.
Set \(D(v)=\sum_{d\in I(Q),\,d\mid v} f(d)\), \(B=(\log k)^{1/4}\log\log k\). Then
\[
 E=\sum_{v=1}^M D(v)^2
 \ll \frac{M}{Q^2}\sum_{g\le2Q}g f(g)^2
 \left(\sum_{j\le2Q/g} f(j)\right)^2
 \ll \frac{M A_Q^2}{Q^2} B .
\]
Indeed a pair \(d,e\) costs at most \(M\gcd(d,e)/(de)\). Majorize the gcd by the sum of common divisors. Step 11 reduces the middle expression to \(O(M\sum_{g\le2Q} f_{1/4}(g)/(g\log(4Q/g)))\).
Group \(2^i\le g<2^{i+1}\) through \(J=\lfloor\log_2(2Q)\rfloor\). Step 11 gives \(O(M\sum_{i=0}^J (1+i)^{-3/4}/(1+J-i))=O(MB/\log k)\) by splitting halfway.

**Step 13 [uses 1,10,12, perfect sets].** For perfect \(S\) put \(Y_b=\sum_{v\in V_b}D(v)\). Its mean is at most \(5A_Q/(6R)\), and
\[
 \sum_b(Y_b-\overline Y)^2=(k-1)\left(E-(\sum_v D(v))^2/M\right)\le(k-1)E
\]
by expanding and using each nonzero difference once. Thus \(O(kB/R^2)\) cuts can have \(Y_b\ge9A_Q/10\).
At \(Q=k\), outside \(O(kB)\) cuts, unblocked nonpoor denominators have total weight at least \(A_k/20\) by Step 10 since \(k^{15/16}=o(A_k)\). Each has at least \(\varphi(d)/100\) successful unit numerators. In particular
\[
 \#\{b:L(V_b)\le1/k\}=O\left(k(\log k)^{1/4}\log\log k\right).
\]
This holds separately for every unit dilation at every Singer order.

**Step 14 [uses 1,12, ordinary Sidon].** For any \(t\) cuts the multiplicities \(r(v)\) of their pooled speeds satisfy \(\sum r(v)^2\le kt+2t(t-1)\), since a nonzero cut difference has at most two possible integer lifts as a speed-source difference. Hence if all \(Y_b\ge h A_Q\) on those cuts,
\[
 t^2h^2 A_Q^2\le (kt+2t^2)E.
\]
Consequently \(t=O(kB/(hR)^2)\) whenever \(hR\ge C\sqrt B\) for a sufficiently large absolute \(C\), with only \(M\le2k^2\).
For \(R/\sqrt B\to\infty\), this gives \(o(k)\) cuts blocking even a fixed positive weight fraction. At \(R=1\) and Step 10's second height, for \(h/\sqrt B\to\infty\) outside \(o(k)\) cuts, weight at least \(A_k/2\) has at most \(h\) divisible speeds and at least \(\varphi(d)/100\) numerators clearing all other speeds. Apply the bound at \(h/3\), then discard poor denominators.

**Step 15 [uses 2,13–14, prime bands].** For primes alone replace \(D\) by the number of band prime divisors, \(A_Q\) by \(n\). Each speed has at most two such factors, so \(E\le2Mn/(6Q/5)\). Thus for any fixed positive fraction the exceptional count is \(O(k\log k/R^2)\) for ordinary Sidon sets when \(R/\sqrt{\log k}\to\infty\), in particular \(o(k)\).
For perfect sets at all scales the same estimate for blocking at least nine tenths follows by applying Step 13's variance identity to this prime kernel, of mean at most \(5n/(6R)\). At \(R=1\) the Step 10 prime conclusion alone does not remove these blockers.

**Step 16 [uses 2, unrestricted fixed band].** Even without Sidonicity at \(Q=k\), only \(O(k\log k)\) cuts can block at least nine tenths. Freeze lists as in Step 9 with blocks of width \(k/100\) in the entry count, taking the union over each block. Its size is at most \(101k/100\), covering at most \(101/120\) of each prime's residues.
For \(t\) offending cuts in a block, their residue counts \(N_p(r)\) thus have total excess on covered classes \(\gg nt\). Cauchy and orthogonality give
\[
 nt^2\ll\sum_p p\sum_r(N_p(r)-t/p)^2=\sum_p\sum_{j=1}^{p-1}|F(j/p)|^2\ll k^2t,\qquad F(x)=\sum_b e^{2\pi ibx}
\]
with the last sum defining \(F\) over those cuts. Indeed the fractions are separated by \(1/(4k^2)\) on the circle. Bound each sample by the average of \(|F|^2\) on its centered interval of that length plus the integral there of \(2|FF'|\). Sum and apply Parseval with \(\|F'\|_2\le2\pi M\sqrt t\). Use Step 2 and sum over blocks.

**Step 17 [uses 1–2, unrestricted wide bands].** For all sets and cuts each speed blocks at most two band primes. If \(Q/(k\log Q)\to\infty\) the blocked fraction is \(o(1)\) uniformly by Step 2, extending here beyond the stated range of \(R\).
For signed differences without wrapping, the ordinary Sidon incidence bounds of Steps 14–15 and the unrestricted Step 16 bound also hold when zero differences are excluded, using the two signs for the kernel in the ordinary Sidon estimates of Steps 14–15 and the single fixed list in Step 16. If zero counts as divisible then \(b\in S\) gives \(k\) trivially blocked cuts.

**Step 18 [uses 3, variance barrier].** For any nonnegative weights \(f(d)\) of sum one on \(I(k)\), put \(D(v)=\sum_{d\in I(k),\,d\mid v} f(d)\). Then \(\sum D^2\ge\lfloor M/(19k/10)\rfloor\sum_d f(d)^2\) by diagonal terms alone.
For perfect sets this is at least \(100/133-o(1)\), while \((\sum D)^2/M\le25/36\). Step 3 gives total squared deviation of \(\sum_v X_vD(v)\) over cuts equal to \((k-1)(\sum D^2-(\sum D)^2/M)\). Thus this total divided by squared distance from the mean to threshold one is always \(\Omega(k)\). This refers to the variance estimate, not the actual number of bad cuts.

**Step 19 [OPEN_W62I_COMPATIBILITY].** Can one get \(o(k)\) exceptions to strict clearance for all perfect sets, or all ordinary Sidon sets at the second height? At the larger scales of Steps 14–15, the missing test concerns every nonzero signed residue through \(\lfloor d/k\rfloor\), since a noncentral residue beyond one can now obstruct. Step 6 shows the distinction.

**Step 20 [finite checks only].** For the trace generators in the verifier at orders \(5,7,11,13,17,19,23,29,31\), the counts of cuts blocking every prime of \(I(k)\) are respectively \(11,13,28,17,33,37,11,25,27\). The least numbers of successful primes in \(4k<p<8k\) over all cuts are \(3,4,6,8,8,7,11,14,14\).
The replay also checks extremal count laws, weighted identities, both sides of the smoothing inequality, inverse tests, small ordinary Sidon sets and the interval obstruction. Finite checks do not prove asymptotic bounds.
