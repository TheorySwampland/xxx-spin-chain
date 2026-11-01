# The physical source in a shrinking spectral window

Date: 2026-11-01. Status: analytic source-window limit, explicit positive covariance kernel, and fixed-time framed covariance law, not independently reviewed. No numerical computation was performed.

The bounded norming-frame reconstruction has a nontrivial transition at angular width $L^{-1/2}$. At that width the frame remains random, even though the window contains order $\sqrt L$ spectral poles. Its covariance is explicit, and arbitrary signed linear averaging over a bounded rescaled window retains a positive source error. Wider rescaled windows reduce this error at order the inverse width.

The same random frame has a controlled fixed-time action: it is conjugated by the actual cut Wilson line. This identifies its joint coupling to the selected spin path without introducing fresh spectral marks in time. No growing-time interchange or KPZ profile is proved.

## Window and actual source

Use the periodic iid-spin ensemble and notation of [the local spectral law](local-potapov-clock.md). Fix $\theta_0\in(0,2\pi)$, put $\theta(\lambda)=2\operatorname{arccot}\lambda$, and take a real smooth compactly supported function $\phi$ with $\int\phi=1$. Set

\[
f_L(\lambda)=2\pi\sqrt L\,
\phi\bigl(\sqrt L[\theta(\lambda)-\theta_0]\bigr),
\]
\[
T_L=\frac1L\sum_a f_L(\lambda_a)m_{a,0}m_{a,0}^{\mathsf T},
\qquad Y_L=3T_Ln_0.
\tag{1}
\]

These are the actual local-amplitude sources from [the norming-frame theorem](norming-frame-reconstruction.md), not the conserved-amplitude source with its divergent Gram norm. The Cauchy reference measure is $d\theta/(2\pi)$, so the filter normalization is exactly one for sufficiently large $L$.

Let $D(g)=m(g)m(g)^{\mathsf T}$ be the eigenaxis dyad of a noncentral SU(2) matrix, and use the common Brownian spectral family $HV_u$ of the local spectral law. Then

\[
\boxed{T_L\Longrightarrow M_\phi:=\int\phi(u)D(HV_u)\,du.}
\tag{2}
\]

The limit is independent of every fixed initial spin block, including blocks on both sides of the periodic reference cut. All bounded moments in (2), jointly with such blocks, converge.

Here the random-pole quadrature remains controlled despite the moving filter. The discrepancy bound in the frame theorem is $L^{-1}\int|(f_LD_L)'|$. Its expected value is $O(L^{-1/2})$: the filter derivative has $L^1$ norm $O(\sqrt L)$, and the existing compact-label bound $\mathbb E|D_L'|\leq C\sqrt L$ controls the other term. The empirical weighted masses are uniformly bounded by interlacing. The analytic local spectral limit then proves (2). Its limiting curve misses the two SU(2) centers on any compact real parameter interval almost surely: condition on its bounded parameter derivative and use the independent Haar factor with a one-dimensional mesh and three-dimensional small-ball volume.

To include both boundary blocks, condition on any fixed number of initial spins at either end of the ring. Their factors at $\theta_0+u/\sqrt L$ differ from their factors at $\theta_0$ by $o(1)$ uniformly on compact $u$ sets. The independent middle product has limit $HV_u$. Multiplication by the two fixed endpoint factors changes this to $BHV_uA=(BHA)(A^{-1}V_uA)$. Haar invariance and isotropy of the Brownian driver preserve its law, independently of the conditioned blocks.

## Explicit dyad covariance

Put $X(g)=D(g)-I/3$. Define

\[
\boxed{r(u)=\sum_{j=1}^{\infty}
\frac{9}{j(j+1)(2j-1)(2j+3)}
\exp[-j(j+1)u^2/6].}
\tag{3}
\]

The coefficients are positive and sum to one; the first is $9/10$. If
\[
\Pi^{(2)}_{ab,cd}=\tfrac12(\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc})
-\tfrac13\delta_{ab}\delta_{cd},
\]
then the exact limiting covariance is
\[
\boxed{\mathbb E[X(HV_u)_{ab}X(HV_v)_{cd}]
=\frac{2}{15}r(u-v)\Pi^{(2)}_{ab,cd}.}
\tag{4}
\]

One explicit harmonic calculation proves the coefficient in (3). Write $H=\cos\chi I+i\sin\chi\,m\cdot\sigma$. Haar radial measure is $2\sin^2\chi\,d\chi/\pi$. In the conjugation-spin-two sector, the spin-$j$ radial harmonic is
\[
R_j(\chi)=\sin^2\chi\,C_{2j-2}^{3}(\cos\chi),\qquad j\geq1.
\]
Gegenbauer orthogonality gives
\[
\langle1,R_j\rangle=\frac34,\qquad
\|R_j\|^2=\frac{j(j+1)(2j-1)(2j+3)}{16}.
\]
The first identity also follows by expanding
$\langle(1-2t\cos\chi+t^2)^{-3}\sin^2\chi\rangle=(3/4)/(1-t^2)$.
Thus the squared radial projection weights are exactly those in (3). Their sum is one, also directly by telescoping. The relative matrix $V_u^*V_v$ has heat coefficient $e^{-j(j+1)(u-v)^2/6}$, while $HV_u$ is Haar and independent of it. Angular isotropy and $\|X\|_F^2=2/3$ give (4).

For
\[
Q_\phi=\iint\phi(u)\phi(v)r(u-v)\,du\,dv,
\]
(2)–(4) and independence of $n_0$ imply
\[
\boxed{\lim_{L\to\infty}\mathbb E|Y_L-n_0|^2=2Q_\phi,
\qquad
\lim_{L\to\infty}\mathbb E(Y_L\cdot n_0)=1.}
\tag{5}
\]
The source retains full contact but an excess norm. For nonnegative $\phi$ supported in $[-R,R]$, $2Q_\phi\geq(9/5)e^{-4R^2/3}>0$. Collapsing the rescaled window to one point gives error two.

## Positive capacity of a finite window

The obstruction is not confined to positive weights. With Fourier convention $\widehat r(\omega)=\int e^{-i\omega u}r(u)du$, (3) gives
\[
\widehat r(\omega)=\sum_{j\geq1}
\frac{9\sqrt{6\pi}}{[j(j+1)]^{3/2}(2j-1)(2j+3)}
 e^{-3\omega^2/[2j(j+1)]}.
\tag{6}
\]
In particular there are absolute positive constants such that
\[
\boxed{c(1+\omega^2)^{-2}\leq\widehat r(\omega)
\leq C(1+\omega^2)^{-2}.}
\tag{7}
\]
For $|\omega|\geq1$, the lower bound follows by retaining $j\geq|\omega|$. For the upper bound, split those terms from the dyadic ranges $j\asymp2^{-k}|\omega|$; their respective bounds are $C|\omega|^{-4}$ and $C|\omega|^{-4}2^{4k}e^{-c4^k}$. Bounded frequencies are handled by the first term and the convergent sum.

Let $\mu$ be any finite real signed measure supported on $[-R,R]$ with total mass one. Its energy $Q(\mu)=\iint r(u-v)d\mu(u)d\mu(v)$ obeys
\[
\boxed{\inf_\mu Q(\mu)\asymp\frac1{1+R}.}
\tag{8}
\]
For the lower bound choose a smooth function $\psi_R$ equal to one on the support, with $\|\psi_R\|_{H^2}^2\leq C(1+R)$. Fourier Cauchy–Schwarz and (7) give
$1=|\int\psi_Rd\mu|^2\leq C(1+R)Q(\mu)$.
For the upper bound use a smooth probability density of width $R$ when $R\geq1$, and a point mass when $R<1$. This also covers any completion of signed filters for which the energy and mass pairing are defined. It does not address prelimit coefficient families without a controlled window/source limit.

For a fixed smooth probability density $\phi$ and $\phi_R(u)=R^{-1}\phi(u/R)$,
\[
\boxed{2Q_{\phi_R}\sim\frac{2c_r}{R}\|\phi\|_2^2,
\quad
c_r=\sqrt{6\pi}\sum_{j\geq1}
\frac{9}{[j(j+1)]^{3/2}(2j-1)(2j+3)}.}
\tag{9}
\]
This follows from integrability of $r$ and the approximate-identity limit. Thus the order in (8) is sharp. The statement is first $L\to\infty$ at fixed $R$, then $R\to\infty$. A slow diagonal supplies some shrinking windows wider than $L^{-1/2}$ which reconstruct the spin, but no quantitative unrestricted growing-window theorem is asserted.

## Fixed physical time and its retained coupling

Let $O_t$ be the SO(3) rotation of the actual cut Wilson line at $\lambda_0=\cot(\theta_0/2)$ in [the local spectral law](local-potapov-clock.md). For every fixed compact time interval, the source process has the joint limit
\[
\boxed{Y_L(t)\Longrightarrow
Y_\phi(t)=3O_tM_\phi O_t^{\mathsf T}n_0(t),}
\tag{10}
\]
where $M_\phi$ is independent of the entire selected physical path in this limit. The same random matrix is used at every time.

The independence is an ordered-limit consequence, not an assumption that temporal marks refresh. Joint tightness combines the analytic spectral limit with the [selected ring-path theorem](critical-ring-limit.md). In any joint subsequential limit the spectral field is independent of every finite initial spin block, hence of the full initial configuration. The selected path is a deterministic function of that configuration by the ring-path identification. Therefore it is independent of the limiting initial spectral field. The cut Wilson line is a measurable function of the local path; its continuity on nonsingular compact paths and the uniform collision bound pass it through that limit. Finally the window connections differ from the central connection by $O(L^{-1/2})$ in $L^p$, $p<2$, uniformly on fixed time intervals. The exact periodic Lax conjugation proves (10). No particular coupling of the finite and infinite initial configurations is needed.

Set $u=n_0(t)$ and $v=n_0(0)$. The isotropic matrix covariance (4) gives the explicit laws
\[
\boxed{\mathbb E[Y_\phi(t)\cdot n_0(0)]
=\mathbb E[n_0(t)\cdot n_0(0)],}
\tag{11}
\]
\[
\boxed{\mathbb E[Y_\phi(t)\cdot Y_\phi(0)]
=\mathbb E[u\cdot v]
+\frac{3Q_\phi}{5}\mathbb E\!\left[
 u^{\mathsf T}\{O_t^2+\operatorname{tr}(O_t)O_t-\tfrac23I\}v\right].}
\tag{12}
\]
Indeed $M=I/3+X$ and
$\mathbb E[XAX]=Q_\phi[A^{\mathsf T}+\operatorname{tr}(A)I-(2/3)A]/15$.
The error process $Y_\phi-n_0$ is orthogonal to the physical spin process at every pair of times. Its autocovariance is positive definite, so the limiting source temporal spectral measure is the physical spin measure plus a positive excess measure of mass $2Q_\phi$. The factor involving $O_t$ in (12) retains the actual temporal dynamics; its value has not been evaluated.

For two fixed profiles with distinct $Q_\phi$, a signed linear combination of their autocovariances cancels that one common excess function and recovers the physical covariance. This is an exact fixed-time source relation, not an independent formula for the unknown covariance. The local amplitudes $n_0(t)\cdot m_a(t)$ remain time dependent.

These results identify the actual spectral-window scale, its positive source cost, and its fixed-time evolution. Conserved pole spacing and static Haar marks alone still do not determine a temporal frequency law. Uniformity as time, the central label, or the observation packet grows remains open; no stationary KPZ conclusion is claimed.
