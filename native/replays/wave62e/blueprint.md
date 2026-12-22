# Wave 62E — Midpoint losses and transfer to interior denominators

**Step 1 [setting].** Fix \(0<b=C-2\le1/4\), \(a=(1-b)/3,\ L=a+b\). Take positive integer sets \(V_n\subset[1,Cn]\) of size at most \(n+o(n)\) with \(\Pr_{t\in[0,1]}(\min_{v\in V_n}\|vt\|>1/n)\to0\). Write \(f\in[0,1]\) for a subsequential weak density
of \(n^{-1}\sum_{v\in V_n}\delta_{(v/n,v)}\) against real length times profinite Haar, extended by zero. Case 1 means no profinite unit \(s\) gives \(\sum_{j\in\mathbb Z}F(x+2j,t+js)=1\) almost everywhere for
\(F(x,t)=f(x,t)+f(-x,-t)\). All profile assertions are almost everywhere. Write \(E,O\) for even and odd means, \(\rho(r)=\prod_{p\mid r}(1-1/p)\).

**Step 2 [THM_W60A_PRODUCTS].** For \(Q=(C,s)\), any unit \(s\), and \(v=(x,t),\ 0<x<C/2\), put \(z=f(v)+f(Q-v),\ B=f(v)f(Q-v),\ N=1-z+B,\ R=B(v)-N(h)\), with \(h=v/2\) for even marks and \((Q-v)/2\) for odd.
Then \(R\ge0\) except on even \(x\le2b\) and odd \(x\le b\), with \(R\ge-f(v)\) on the odd exception. Folded doubling permutes the space preserving measure (the halving Jacobians at infinity and two cancel).
Thus \(\int R=\int f-C/2\le-b/2\). Expanding \(B=z-1+N\) on even \(x\le b\) cancels the even predecessor terms. The odd predecessors through \(b\) combine with their own remainders, giving the strengthened budget
\[
 \int_{\mathrm{even},\ x\le b}z+\int_{\mathrm{even},\ b<x\le2b} B+  \int_{\mathrm{odd},\ x\le b}(z-N(h))+\int_{2b<x<C/2}R\le b/2 .
\]
We dropped nonnegative odd remainders on \((b,2b)\). The third integrand equals \(1-N(v)+R(v)\ge0\). Dropping it gives the exterior test (A).

**Step 3 [THM_ALL_RAYS, THM_W34B_MOD6_PRESSURE, BARRIER_W58A_TRIPLES].** Use the strict mixed triple \(x,y,x+y\) for \(y>C/2,\ x>0,\ x+2y<3\) (M), and for \(0<x<y\le C/2,\ x+2y>C,\ 2x+3y<4\) (X).
In the uses of X below \(y>1,\ x\le b/2\). Take columns \((x,R'),(y,-S)\) with \(yR'+xS=1\). For X interpolate from just inside \(R'>3/4,\ S>1/2,\ 2R'-S>1\) near \((3/4,1/2)\) toward \((1,1)\).
For M take \(R'\) just above \((1+x)/(y+2x)\) with \(S=(1-yR')/x\). In both cases \(R'+S>1,\ 2R'-S>1\) exclude opposite signs and two first columns with at most one second.
Two seconds alone fail by size or slope, and \(x+2y>C\). On primitive marks (no shared prime) some row is full or the sum is at least two. Also \(f(v)+f(2v)\ge1\) for \(x<(3-C)/2\) by the pure test at denominator between \(C+2x\) and 3 above 2.

**Step 4 [2–3, THM_UNIT_PRESSURE, THM_UNIT_MEAN, OBJ_W62E_BAND].** First test the following restricted relaxation. Fix \(0<e\le\min(b,1/100),\ 0<w\le1/24\). Above one take precisely odd marks on
\((2-a-e,2+e)\cup J,\ J=(7/6-w,7/6+w)\). Below one allow any deficits on even marks in \((0,L)\) only. Require mass at most one, Step 2 signs and (A), pure doubling as in Step 3, all M with \(y\in J\),
mean at least \(5/12\) over primes above three at unit binary and ternary marks on \((7/4,2)\), rough collars of THM_UNIT_PRESSURE (1) for some positive constant, and (5) for odd omissions on \((2-a,2)\).
At \(9/4,\ e=w=1/512\) omit evens on \((1/4,1/2)\cup(1/16,1/8)\). Exact screening gives mass \(249/256\) and (A) cost \(49/512\) for either unit modulo four by odd scaling.
The verifier uses the unit 1 and all four input classes on the exact common grid. The collars require fullness at sufficiently high totient ratio on the closed left strip, slightly beyond its far end and slightly right of two. Pressure (5) is vacuous.

**Step 5 [4, EX_W62E_BAND].** In this family a profile exists exactly for \(e+w\le(7b-1)/18\). Pair the even nodes on \((L/4,L/2)4^{-j}\) with their doubles for \(j\ge0\). They partition the real bands,
but doubling only covers multiples of four in the upper bands. To count the missing mass, charge at most one per pair and all unmatched upper nodes, giving at most \(L/3\) in total. Demand is \(a/2+e+w\).
Omitting all evens on \((L/2,L)4^{-j}\) attains the bound and gives pure doubling even through one. For both constructions an empty slot \(h\le1\) with \(h>b\) is impossible since a missing low mark reflects into the full odd strip.
An empty low slot through \(b\) doubles into the even exception. A slot above one folds into the selected odd prefix. This proves the signs and hence (A) by Step 2. In M on \(J\), either \(x\) is present or \(y\) is odd and present.
The collars hold with sufficiently small constants. Strict slack precludes a tiling by integration. But M near \(y=39/32\) kills the whole family, since for \(0<x<L\) both upper positions lie between \(J\) and the strip and \(x+2y<3\).
Primitive completions have positive measure for almost every input by convergence of the reciprocal prime loss. Thus all low deficits vanish.
This is a sharp barrier for a neighborhood of the specified frame only. Feasibility for all M on unrestricted profiles remains undecided.

**Step 6 [2–3, THM_W45C_REPAIR, OBJ_W62E_MIDPOINT].** Now use actual Case 1 profiles. Average Step 2 over uniform units (product of local unit probabilities). At odd input position \(u<b\) denote the conditional mean of \(z-N(h)\) by \(r(u)\).
Set \(D=1-O,\ Z=D+r,\ U(u)=O((C-u)/2),\ V(u)=O((C+u)/2)\). One midpoint is odd, equally often on either side, with uniform odd mark even for fixed \(s\). Hence \(2Z\ge U+V\).
Average triples with prescribed even input valuation and odd partner. At odd primes assign probability \(1/p\) to each of the three kernel lines, spreading the remainder equally on other lines, uniform nonzero points and Haar lifts.
All outputs are Haar. Total variation from Haar per prime is \(O(p^{-2})\), giving absolute continuity by finite truncation. At two use an independent uniform odd partner. Nonconstant affine real lines follow by translation from good lines and
\(L^1\) continuity, including one-sided limits from the strict region.

**Step 7 [6].** Use eight equal bins numbered \(0,\ldots,7\) in \((0,b)\), subscripts denoting means. Let \(A,P,H\) denote means at valuation one, odd positive valuation, and positive even valuation respectively.
Then \(E=(2P+H)/3,\ 4P\ge3A\). Doubling sends the odd valuation law to the positive even one. With \(\bar H_i=(H_{2i}+H_{2i+1})/2\) and similarly for \(A\), we have
\[
 P_i+\bar H_i\ge1\ (0\le i<4),\qquad  P_i/2+Z_i\ge1/2,\quad \bar A_i\ge D_i\ (i=2,3),\qquad E_0+2Z_2+2Z_3\ge1.
\]
Use pure doubling and X at \(x=u,\ y=(C-u)/2\) from above, giving \(P+U+V\ge1\). For the last row take \(u=(2+t)b/8,\ v=(4-t)b/8,\ 0<t<1\), and M at \(x=(v-u)/2,\ y=(C+u)/2\). Its last two odd means are \(V(u),V(v)\).

**Step 8 [2, THM_UNIT_MEAN].** At even \(h=(x,t),\ b/2<x<b\), average \(B(2h)\ge(1-f(h))f(Q-2h)\). Fix the residue of \(t\) at three and keep only unit residues of \(s-2t\), of probability \(w=1\) or \(1/2\)
according as \(3\mid t\) or not. The reflected odd mean is at least \(5/12\) since \(C-2x\in(7/4,2)\). Conditional on the digits at three, the binary and higher ternary output digits are independent of the input.
On the other primes convolution by uniform units has norm at most \(1/4\) on mean-zero functions. Indeed a nontrivial local character averages to zero above conductor \(p\), otherwise to \(-1/(p-1)\).
Use finite Fourier expansion, then cylinder approximation, with multiplication by \(-2\) preserving Haar. Thus for conditional input mean \(m\), averaging before restoring the residue gives
\[
 \mathbb E B(2h)+3m/10\ge 3m/10+w(5(1-m)/12-\sqrt{m(1-m)}/8).
\]
The two lower bounds are at least \(545/2000,397/2000\) respectively by weighted AM-GM, averaging to at least \(223/1000\).

**Step 9 [6–8].** Normalize by \(b/2\). Excluding the odd right integral and tail, the price is at least
\[
 \sum_{i=0}^7(E_i+r_i)/8+223/2000-(3/80)\sum_{i=4}^7 E_i\ \ge\ 5413/12000.
\]
Indeed Step 8 retains just multiples of four via \(v=2h\) on \(b/2<x<b\). Subtract Step 7 slacks with weights \((17,20,14,14)/240\), then \(1/20,7/80\) per middle bin and \(3/160\) on the last row. Only nonnegative coefficients remain
on valuation one, positive even and odd at least three means, deficits and refunds. Replay gives a matching primal for this affine subproblem.
Thus throughout \(2<C\le9/4\), writing \(I=\int_2^C O\), the necessary law is \(I+2\int_{x>2b}\mathbb E_s R\le6587b/12000\) on the slot domain.

**Step 10 [3, THM_W58A_CONTACT Step 3, THM_UNIT_MEAN, THM_UNIT_PRESSURE].** Now take \(b=1/256,\ a=85/256\). Write \(B_0=\mathbb Z_2\times\mathbb Z_3,\ G=\prod_{p\ge5}\mathbb Z_p\).
Let \(g\) average \(f\) over \(G\), and \(\beta\) be its essential infimum at \(y=2-d,\ 0<d<a,\ r\in B_0^\times\).
Pressure (1) gives fullness on this whole strip for \(\rho>1-\eta\) with fixed \(\eta>0\), by cylinder truncation as in that theorem.
Independently of \(r,y\), avoid primes \(5\) through \(P\) with positive probability. The remaining expected reciprocal loss is \(\sum_{p>P}p^{-2}<\eta/2\) for large \(P\).
Markov and Fubini give \(\beta>0\). Fix a typical such pivot \((y,r)\) of mean \(m\). Below, arithmetic on positions includes the corresponding low marks.
For \(0<v<y/2\) with arbitrary low mark put \(Z(v)=g(v)+g(y-v)+g(y+v)\). Its integral is total mass since \(3y/2>C\).
THM_PIVOT_PRICE applies if on primitive high pairs either the pivot is full or at most \(j\) unary partners sum to at least one, each having unit coefficient on the free input after rescaling.
At exponent \(1/40\) its product bounds \(c_3=0.546,c_5=0.486\) from THM_UNIT_MEAN Step 2 give partner mean sum at least \(1-\epsilon_j,\ \epsilon_j=(m/c_j)^{40}\), since certainty has probability at most \(m\).
The unshifted frame has only \(y,v,y\pm v\) since \(1<y<2,\ 2y-v>C\). Low inputs are primitive by \(r\). THM_ALL_RAYS gives certainty or sum at least two on primitive high pairs, hence \(Z(v)\ge1-\epsilon_3\).
For odd \(u<d\), set \(x=(y-u)/2\). In integer labels scaled by \(n\), write \(U,V,X,Y,A,B,J,K\) for presence of \(u,2u,x,x+u,y-u,y+u,y-2u,y+2u\).
On coprime odd inputs with \(y\) absent, outside \(o(n^2)\) pairs, \(U+V,X+A,Y+B,U+A+B,V+J+K,X+Y\ge1\), and \(U=0\) implies \(A+J,B+K\ge1\).
Here \(2u<2a<1-a<y/2\). These are THM_UNIT_PRESSURE Steps 2–5 and zero shifts at \(u,2u,x\), valid since \(u<a,\ 2y-3u>4-5a>C,\ x,x+u\in(C/3,1),\ y+x>3-2a>C\).
The eight bits sum to at least four by \(V,X+Y,A+J,B+K\) if \(U=0\), or by \(U,V+J+K,X+A,Y+B\) otherwise. Pure doubling makes \(UV+XA+YB+J+K\) this sum minus three.
As in THM_UNIT_MEAN Step 5, extract unary product profiles. Each equals the sum of the two component profiles minus one by purity, so the five partner means sum to \(Z(u)+Z(2u)+Z(x)-3\).
Thus the six unary bits on \(2x+u,u,x,x+u,2x-u,2x+3u\) miss together on only \(o(n^2)\) primitive inputs in the odd cylinder. THM_ALL_RAYS Steps 1–7 give the disjunction. At odd primes this change has unit determinant, and at two, odd \(u\) ensures primitivity while Haar \(x\) gives uniform odd \(2x+u\).
Free coefficients \(1,-1/2,1/2,-2,2\) are units on \(G\), so \(Z(u)+Z(2u)+Z(x)\ge4-\epsilon_5\). The images preserve length times Haar and are disjoint by parity and \(x>1-d>2d\).
Put \(\ell=\max(d,a-d)\). Use \(0<h<\ell/2\) with \(3\mid s,\ \nu_2(s)\in\{2,4,\ldots\}\). Slots \(h,2h\) avoid the preceding images by valuation and size and are mutually disjoint by valuation.
For \(v=h,2h\) use \(y+v\) if \(d\ge a-d\), else \(y-v\). Since \(v<\ell\), both land strictly in the strip, with marks \(r\pm s,r\pm2s\) units at two and three, hence means at least \(\beta\) by Fubini and translation.
Suppose \(\beta<5/12\). Choose typical pivots \(m\downarrow\beta\) with \(m\le1.1\beta,\ m+1+\beta/5<1.5\). Purity gives \(g(v)\ge1/2\) on one slot per pair.
If there \(Z(v)<1+\beta/5\), the four means have sum \(S=m+Z(v)<1.5\). Their forms have pair determinants of magnitude one or two, units throughout \(G\), and the single-slot disjunction holds.
THM_FOUR_RAYS forces maximum \(M>2/3\), else \(S\ge8/5\). For \(t=1-M<1/3\) its Step 3 gives \(t\le\Pr_G(\rho\le S-M)\le\Pr_G(\rho\le1/2+t)\).
THM_TERNARY_CARRY Step 2 before ternary averaging excludes \(10^{-4}\le t<1/3\) by the high-prime tail estimate, so \(t<10^{-4}\).
The maximum is a partner since \(m<1/2\). Two partners are at least \(1/2,\beta\) respectively, leaving other partners of sum at least \(\beta\), so \(t>4\beta/5\). Hence \(S-M<t+\frac{13}{10}\beta<\frac{21}{8}t\), and THM_FOUR_RAYS Step 3 gives \(t\le3(S-M)^2<\frac{1323}{64}t^2<t\) for \(0<t<10^{-4}\), a contradiction.
Integrating, \(1\ge y/2+d/2+\ell\beta/180-d\epsilon_5/2-\epsilon_3\), as the unused pairs have measure \(\ell/36\).
Since \(\ell\ge d,\ \ell>1/8\), the limit forces \(\beta/180\le(\beta/c_5)^{40}/2+8(\beta/c_3)^{40}\), impossible by replay and monotonicity after dividing by \(\beta\).

**Step 11 [10, THM_W38D_P2_NONCOPRIME].** Set \(K=(1-a)/3+a+(1/2-a)/2\). Force odd labels at reciprocal prime sum below
\[
 T(d)=(5/144)\min\{2d/(1-K+d/12),a/(1-K+1/48)\}.
\]
Indeed for an omitted mark \(r\) of totient ratio \(\rho\), let \(B'\) be mass sharing a prime and \(b'\) its part on \((2-2d,2)\) congruent to \(r\) modulo four.
Pressure (5) gives \(1-\rho-B'+b'/2\ge(5/144)\min(2d,a)\) by the unit mean. On sharing inputs pack pure pairs starting in
\(((1-a)/4,(1-a)/2)4^{-j}\) for \(j\ge0\) and \((1-a,1)\), plus odd inputs on \((1/2,1-a)\) with all multiples through height.
The latter use the horizontal ray. Images are disjoint by parity and position and each dilation preserves real times Haar.
Only triples meet the discount on preimage length at most \(\min(2d/3,1/6)\) in one class modulo four. Thus \(B'-b'/2\ge(1-\rho)(K-\min(d/12,1/48))\).
Since \(1-\rho\) is at most the reciprocal sum this proves the test. It transfers to integers except \(o(n)\) labels with any fixed strict margin by finite cylinders and the mean tail bound.

**Step 12 [2,11, THM_W58A_CONTACT Steps 5–8].** Take multiples of four at positions \(x\in(\max(2b,L/4^j),2L/4^j)\), \(j=1,2,3\).
Pair each with its double. These images are disjoint. Select \(w\) as the input if present, else its double, before sampling a denominator.
In the profile version split with weights \(f(v),1-f(v)\le f(2v)\) (the inequality concerns the second weight).
Test the reciprocal sums of \(Q-w/2,Q-w\) below \(T(x/2-b),T(x-b)\). Success pays the selected weight in \(R(w)\), since both reflections are full.
At each odd prime the two forbidden roots for the unit are distinct when the input is a unit and impossible otherwise, for either choice.
Averaging the input gives independent trials across primes with two mutually exclusive hits each of probability \(1/p\).
Let \(W\) integrate this success probability over the bands with factor \(1/4\). Thus the Step 9 tail is at least \(W\).

**Step 13 [12, verify.py].** Replay gives \(W\ge2154800019/2097152000000>1027/10^6\).
Use 128 equal subdivisions per band with left endpoints, dropping the first bin. Forbid hits with \(pt\le1\) at threshold \(t\).
Conditionally other hits have marginal probability at most \(1/(p-1)\) independently across primes. Through 5000 round losses upward in units \(t/96\),
discard totals at least 96 and use Markov against remaining room with tail \(\sum1/(p(p-1))\), rounded up through \(10^6\) then telescoped.
Union-bound the failures. Round probabilities down at scale \(10^{16}\) and prices at \(10^6\). Use zero if \(5000t<1\).

**Step 14 [11–13, THM_RIGHT_CONTACT, THM_W28B_COPRIME_BUDGET, OBJ_W62E_TRANSFER].** Repeat Step 12 with integer inputs at \(cxn,\ c=a/L=85/86\), retaining the original thresholds.
Sample odd \(q=2n+k,\ 0<d=k/n<D=b/2\) uniformly avoiding primes through 2000. Put \(S(q)=\sum_{p\mid q}1/p,\ \rho=\rho(q)\), and let \(M\) be scaled band length divided by four.
Write \(Y(q)\) for successes per \(n\) before imposing coprimality, ignoring pairs missing both endpoints. Both reflected distances are in the strip and dominate the tested distances since \((1-c)x\le b/2,\ 2cx\le a\).
For all but \(o(n)\) integers \(0<m<an\), \(m\) or \(2m\) is present. Otherwise every coprime denominator \(11n/4<Q<23n/8\) gives a miss at \(m^{-1}/Q\) (inverse modulo \(Q\)).
Indeed \(Q-2m>Cn\), so every phase distance is at least \(3/Q>24/(23n)\). Miss intervals of radius \(1/(100n^2)\) persist.
These reduced fractions are distinct (the inverse determines \(m<Q\)) and spaced by at least \(1/(9n^2)\), so the number of failing pairs is \(o(n^2)\).
There are \(n\varphi(m)/(8m)+O(2^{\omega(m)})\) denominators per input. Since \(2^{\omega(m)}\le2\sqrt m=o(n)\) uniformly and \(\sum_{m\le n}m/\varphi(m)=O(n)\) by divisor expansion, discarding \(\varphi(m)/m<\delta\) then sending \(\delta\) to zero proves the claim. This common exceptional list costs \(o(1)\) per sampled denominator after normalization.
For omitted \(q\) (free since \(2q>Cn\)), on coprime \(0<x<q/2\) put \(z(x)=[x]+[q-x]+[q+x]\) with membership brackets. These exhaust representatives since \(3q/2>Cn\).
Put \(N=1_{z=0},\ B=(z-1)_+,\ R(x)=B(x)-N(h)\) with \(h=x/2\) on evens, \((q-x)/2\) on odds. Then \(\sum R=|V_n^*(q)|-\varphi(q)/2\) by folded doubling, counting coprime speeds.
Discard \(J_q\) shifted failures of THM_RIGHT_CONTACT Steps 2–7, with \(\sum J_q=o(n^2)\). If \(R(x)<0\), then \(z(h)=0\), and zero shift forces \(z(x)=1\). Let \(v\equiv2h\bmod q\) be that signed speed.
At \(h^{-1}/q+\tau/(nq),\ |\tau|\le1\), every hit has a signed lift \(w'\equiv jh\bmod q,\ |jn+\tau w'|\le q,\ 1\le j\le4\). Index one is absent and index two uses only \(v\).
For \(|v|>k\), shifting just past \(k/v\) forces \(w'\equiv jh\bmod q,\ j=3,4,\ w'v<0,\ (jn-q)|v|\le k|w'|\) since \(q+Cn<5n\).
Thus always \(|v|\le Ck/(1-d)<3k\), so \(v=2h\) or \(2h-q\). If \(2h>2k\) in the positive case, \(j=4\) is impossible by \(2(2-d)>C\) and \(w'=3h-q\) forces \(h\le k\), since \(2q-3h>Cn\).
For \(v=-x,\ x>k\), \(jh>Cn,\ jh<2q\), hence \(w'=jh-q\). Substitution of \(2h=q-x\) gives \(x\le k\), impossible.
Consequently \(R\ge0\) outside even \(x\le2k\) and odd \(x\le k\), where on the latter \(R\ge-[x]\).
Exactly \(\sum_{2\mid x,\ x\le2k}R=\sum_{2\mid x,\ x\le k}(z-1)+\sum_{2\mid x,\ k<x\le2k}B-\sum_{2\nmid x,\ x\le k}N\) on coprime slots. The odd charges use \(N(x)+[x]\le1\).
Retain successful coprime endpoints \(w>2k\), each with \(R(w)\ge1\) from \(w,q-w,q-w/2\) present. Noncoprimes cost at most \(nMS(q)+o(n)\) by inclusion-exclusion. Step 11 losses are negligible by injectivity with fixed margins, then exhaustion.
Hence \(\sum R\ge n(Y-MS)+\sum_{2\mid x,\ x\le k}[x]-\rho k-J_q-o(n)\), since each prefix parity has \(\rho k/2+o(n)\) coprime labels.
Coprime inputs of odd binary valuation below \(k/2\) give disjoint pure pairs in this even prefix, paying \(\rho k/6-o(n)\) by truncating valuations and inclusion-exclusion.
Complement packing at zero width gives \(|V_n^*(q)|/n\le\rho+3(1-\rho)/8+o(1)\), so \(\sum R/n\le3(1-\rho)/8-\rho d/2+o(1)\).
Combining gives \(Y\le\rho d/3+(3/8+M)S(q)+J_q/n+o(1)\). Hence \(\mathbb E_q[1_{q\notin V_n}(Y-d/3-(3/8+M)S(q))_+]=o(1)\) since the sample has positive density.

**Step 15 [14].** Over all sampled \(q\), \(\mathbb E Y\ge cW-o(1)\). Indeed the choice is made before sampling, so at primes above 2000
unrestricted denominator digits give the same single-hit marginals but simultaneous probability \(1/p^2\) after averaging the input.
This improves joint success by conditioning on all other primes (the mixed difference of the two pass indicators' product is nonnegative).
Conversely \(\mathbb E_q[(Y(q)-2cW-2MS(q))_+]=o(1)\). Count both possible choices separately. For fixed denominator and uniform input,
only primes dividing it change the two-root trial, increasing simultaneous probability by \(1/p\) each at most.
These arguments use CRT at finite cutoff, then injectivity of each reflected map for fixed choice to bound average reciprocal tails by \(O(1/P)\) beyond cutoff \(P\).
In the lower estimate the two roots over unrestricted digits coincide exactly at primes dividing the input, independently of the endpoint choice, so CRT applies to the divisibility pattern alone.
The marginal sums have no atoms since finite equal sums of distinct prime reciprocals determine every digit by reduction modulo each prime,
and the largest atom tends to zero by divergence of prime reciprocals. Thus truncation converges at the thresholds.

**Step 16 [9,13–15, THM_CASE2_ALL_HEIGHT].** The avoidance fraction among odds exceeds \(147/1000\), mean \(S\) is below \(1/15000\), and \(3/8+3M<1/2\).
Thus \(cW\le D/6+1/30000+2cW\Pr(q\in V_n)+o(1)\) under sampling. Counting these selected denominators gives \(I\ge(147/1000)D(cW-D/6-1/30000)/(2cW)\).
Substitution at \(W=1027/10^6\) already exceeds Step 9's budget by \(10718459b/16116000000\), and the bound increases with \(W\).
Padding preserves Case 1. Compactness and Case 2 give grid stability through \(2+1/256\), namely \(\min_{m=1,2}|V_n\triangle m[1,n]|=o(n)\). The larger unrestricted interval remains open.
