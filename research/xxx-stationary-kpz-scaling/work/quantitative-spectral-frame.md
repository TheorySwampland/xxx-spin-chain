# Quantitative concentration of a shrinking spectral frame

Date: 2026-11-01. Status: finite-volume covariance and random-pole source estimates, not independently reviewed. No numerical computation was performed.

The local spectral field has a quantitative finite-volume mixing estimate on a shrinking window. It gives an explicit error for the actual norming-frame average, including its random-pole quadrature. A conditional version, paired with the spatial spin martingale and its exact moments, gives a source-replacement bound uniform over every normalized packet on the ring. No independent spectral marks or finite-volume Haar replacement is assumed.

## A finite coupled-angle bound

Use $U_L(\theta)$ and its exact interaction picture from [the local spectral law](local-potapov-clock.md). Write

\[
D(U)=mm^{\mathsf T},\qquad X(U)=D(U)-I_3/3,
\]

where $m$ is the unit eigenaxis of $U\in\mathrm{SU}(2)$; the sign is immaterial. The two central matrices have probability zero in the regimes below. Fix a compact interior angle set $K\subset(0,2\pi)$. There are constants $C,c>0$, $\rho<1$, and $m_0$ such that for $\theta,\phi\in K$, $|\Delta|=|\phi-\theta|$ sufficiently small, and $m_0\leq m\leq L/2$,

\[
\boxed{
\left|\mathbb E[X_{ab}(U_L(\theta))X_{cd}(U_L(\phi))]\right|
\leq C\left[e^{-c(L-m)\Delta^2}
+|\Delta|\sqrt m+\rho^m\right].
}
\tag{1}
\]

The same estimate holds conditionally on any fixed values of the first $q$ physical spins, with $L-m$ replaced by $L-m-q$, provided $q+m<L$. The centering remains $I_3/3$; a separate conditional mean subtraction is not needed for the bound. In particular the constants remain uniform for $q\leq L/4$ and $m\leq L/4$.

## Suffix refresh without discarding the relative walk

For the base angle $\theta$, the transformed spins $X_j^{\rm spin}=D_\theta n_j$ are iid. To avoid confusion with the centered dyad, denote their slow product by $R_L(\Delta)$. The exact identities are

\[
H_L:=U_L(\theta)=U_L^{X^{\rm spin}}(-\theta)^\dagger,
\qquad U_L(\phi)=H_LR_L(\Delta).
\tag{2}
\]

Split the final $m$ transformed spins off the slow product:

\[
R_L(\Delta)=R_{\rm tail}(\Delta)R_{\rm pre}(\Delta).
\]

Unitarity and the mean of one factor give

\[
\mathbb E\|R_{\rm tail}(\Delta)-I\|_{\rm HS}^2
=4[1-\cos(\Delta/2)^m]\leq Cm\Delta^2.
\tag{3}
\]

The fast product formed from this same suffix has a Haar density bounded by a constant, and total-variation distance from Haar at most $C\rho^m$, uniformly in its prefix and in $\theta\in K$. This follows from the SU(2) character coefficients

\[
c_d(\theta)=\frac{\sin(d\theta/2)}{d\sin(\theta/2)},
\qquad \sup_{d\geq2,\theta\in K}|c_d(\theta)|<1,
\qquad |c_d(\theta)|\leq C_K/d.
\tag{4}
\]

After a fixed number of steps the Fourier density series is absolutely convergent; its remaining power gives the stated exponential total-variation estimate.

The dyad's singularity at a central matrix is integrable in the needed norm. If $G=g_0I-i g\cdot\sigma$, then, off its centers,

\[
\|D(G')-D(G)\|\leq C\frac{\|G'-G\|}{|g|}.
\tag{5}
\]

Haar measure has radial density $2\sin^2\chi/\pi$, so $\int\sin^{-2}\chi\,d\mathrm{Haar}<\infty$. Conditional on the prefix, $G=H_LR_{\rm pre}$ has a uniformly bounded Haar density supplied by the fast suffix. Cauchy–Schwarz, (3), and (5) therefore give

\[
\mathbb E\|D(H_LR_L)-D(H_LR_{\rm pre})\|
\leq C|\Delta|\sqrt m.
\tag{6}
\]

The slow suffix and the fast suffix are not independent. Equation (6) uses their moment and marginal density bounds only, and therefore does not require such independence.

With the slow suffix removed, the fast suffix may be replaced by Haar, conditionally on the prefix, at cost $C\rho^m$. The remaining expectation is a Haar autocorrelation of two centered dyad components, evaluated along the central relative walk $R_{\rm pre}(\Delta)$.

For small nonzero $\Delta$, its mean-zero convolution operator obeys

\[
\boxed{\sup_{d\geq2}|c_d(\Delta)|\leq e^{-c\Delta^2}.}
\tag{7}
\]

For $d|\Delta|\leq1$, expand the character average to obtain a loss at least $c(d^2-1)\Delta^2$. For $d|\Delta|\geq1$, the sinc formula in (4), with $\Delta$ restricted to a small fixed interval, is bounded away from one. These two regimes prove (7). The Haar autocorrelation is bounded by the $L^2$ operator norm of this convolution, giving $Ce^{-c(L-m)\Delta^2}$. Equations (6)–(7) prove (1).

If the first $q$ original spins are fixed, their transformed prefix is fixed as well, and the remaining transformed spins are still iid uniform. The relative walk then has $L-m-q$ fresh factors followed by a fixed matrix. Translation by that matrix is unitary on Haar $L^2$ and commutes with the central convolution, so the same autocorrelation contraction applies uniformly. This proves the conditional assertion.

## A normalized angular window

Let $w$ be a fixed bounded nonnegative compactly supported probability density, and let the angle window remain inside $K$. Define

\[
\mathcal D_{L,\delta}
=\int\frac1\delta w\left(\frac{\theta-\theta_0}{\delta}\right)
D(U_L(\theta))\,d\theta.
\tag{8}
\]

Choose $m=\lceil C_M\log(e+L)\rceil$ so that $\rho^m\leq CL^{-M}$, and take $L$ large enough that $m\leq L/4$. Integrating (1) over the two angles gives

\[
\boxed{
\mathbb E\|\mathcal D_{L,\delta}-I_3/3\|^2
\leq C_{K,w,M}\left[
\frac1{\sqrt L\,\delta}
+\delta\sqrt{\log(e+L)}+L^{-M}\right].
}
\tag{9}
\]

The first term is the integral of the Gaussian correlation envelope; the second bounds the discarded slow suffix. Formula (9) also holds conditionally on the first $q\leq L/4$ spins, uniformly in their values. No finite-volume Gaussian law for the matrix source is used.

The same bound holds for a normalized window in a real spectral coordinate $\lambda$ confined to a compact set, since $\theta=2\operatorname{arccot}\lambda$ has derivative bounded above and away from zero there. Constants may depend on that compact set; the estimate is not uniform at spectral infinity.

## Actual random-pole frame

Let $f_\delta(\lambda)=\delta^{-1}f((\lambda-\lambda_0)/\delta)$, where $f\geq0$ is fixed, smooth, compactly supported, and has nonzero integral. Put

\[
\nu(d\lambda)=\frac{d\lambda}{\pi(1+\lambda^2)},
\qquad c_\delta=\int f_\delta\,d\nu,
\]

\[
\mathsf M_{L,\delta}
=\frac1{Lc_\delta}\sum_{a=1}^{L}f_\delta(\lambda_a)
m_am_a^{\mathsf T}.
\tag{10}
\]

This is the actual norming-frame sum. The poles and axes are sampled jointly from the same spin configuration. The deterministic interlacing quadrature and the derivative estimate in [the norming-frame construction](norming-frame-reconstruction.md) give

\[
\left\|\mathsf M_{L,\delta}
-c_\delta^{-1}\int f_\delta(\lambda)D(U_L(\theta(\lambda)))\,\nu(d\lambda)
\right\|_2
\leq C\left[\frac1{L\delta}+\frac1{\sqrt L}\right].
\tag{11}
\]

Indeed the pathwise discrepancy is at most $L^{-1}\int|(f_\delta D)'|\,d\lambda$. Apply Minkowski in $L^2$, use $\|f_\delta'\|_1=O(\delta^{-1})$, $\|f_\delta\|_1=O(1)$, and the established compact-uniform bound $\|D'\|_2\leq C\sqrt L$. The normalization $c_\delta$ stays bounded above and below. This improves the earlier use of the same quadrature only in mean norm; no new pole independence is needed.

Combining (9) and (11), for example with $M=1$, yields

\[
\boxed{
\varepsilon_{L,\delta}^2:=(\mathbb E\|\mathsf M_{L,\delta}-I_3/3\|^2)
\leq C\left[
\frac1{\sqrt L\,\delta}
+\delta\sqrt{\log(e+L)}
+\frac1{L^2\delta^2}+\frac1L\right].
}
\tag{12}
\]

In particular $\delta_L=R_L/\sqrt L$ gives

\[
\boxed{
\varepsilon_{L,\delta_L}^2
\leq C\left[R_L^{-1}
+\frac{R_L\sqrt{\log(e+L)}}{\sqrt L}
+\frac1{LR_L^2}+\frac1L\right].}
\tag{13}
\]

Thus $1\ll R_L\ll\sqrt{L/\log L}$ is one explicit admissible shrinking-band regime. Balancing the first two terms gives $\delta_L=L^{-1/4}\log(e+L)^{-1/4}$ and squared error $O(L^{-1/4}\log(e+L)^{1/4})$. These are sufficient bounds, not sharp fluctuation asymptotics.

The physical local source is $3\mathsf M_{L,\delta}n_0$. Since $|n_0|=1$, (12) gives its squared reconstruction error at most $9\varepsilon_{L,\delta}^2$, without assuming independence between $n_0$ and the frame. Stationarity can then preserve that same-ring source error under time evolution. Growing-time removal of the Wilson line is a separate estimate, and no stationary KPZ profile is inferred from this static concentration theorem.

## Conditional random-pole estimate

Let $\mathcal F_q=\sigma(n_0,\ldots,n_{q-1})$, where $0\leq q\leq L/4$. The actual random-pole frame satisfies the almost-sure conditional estimate

\[
\boxed{
\mathbb E\!\left[\|\mathsf M_{L,\delta}-I_3/3\|^2\mid\mathcal F_q\right]
\leq C\left[
\frac1{\sqrt L\,\delta}
+\delta\sqrt{\log(e+L)}
+\frac1{L^2\delta^2}+\frac1L
+\frac{q^2}{L^2}\right].
}
\tag{14}
\]

The constants are uniform in the conditioned spin values. This is a conditional second-moment bound about the deterministic matrix $I_3/3$; it does not assert conditional independence or subtract a random conditional mean.

Only the quadrature step needs an additional argument beyond (9). At a fixed real label, the interaction-picture spins are iid; after conditioning on $\mathcal F_q$, their first $q$ values are fixed and their remaining $N=L-q$ values are iid uniform. Write the differentiated-product vector as

\[
Y_L=y_q+Y_N^{\rm tail},\qquad |y_q|\leq q.
\tag{15}
\]

The terminal fast matrix is a fixed translate of the inverse fast product of the tail. The compact-group moment-density estimate in [the thermodynamic source calculation](thermodynamic-norming-source.md) applies to that tail. It gives uniformly bounded terminal density and a second-moment density bounded by $C_KN$, since $N\geq3L/4$ and its exponentially small error is absorbed into that bound. A fixed translation and inversion preserve Haar measure. Therefore, uniformly in $g\in\mathrm{SU}(2)$, the label in a compact set $K$, and all conditioned prefix values,

\[
\boxed{
\frac{\mathbb E[|Y_L|^2\mathbf1_{U_L\in dg}\mid\mathcal F_q]}{dg}
\leq C_K(L+q^2).
}
\tag{16}
\]

Here the bound $|y_q+Y_N^{\rm tail}|^2\leq2q^2+2|Y_N^{\rm tail}|^2$ is sufficient; no mixed moment cancellation is required. The eigenaxis derivative obeys $\|D'\|^2\leq C_K|Y_L|^2/\sin^2\chi$. Haar integrability of $\sin^{-2}\chi$ and (16) imply

\[
\boxed{
\sup_{\lambda\in K}
\left(\mathbb E[\|D'(\lambda)\|^2\mid\mathcal F_q]\right)^{1/2}
\leq C_K(\sqrt L+q).
}
\tag{17}
\]

The bounded conditional terminal density also justifies pathwise quadrature: conditional on any prefix, the same mesh argument as in [the frame construction](norming-frame-reconstruction.md) shows that the matrix path avoids the two centers on a compact label interval almost surely. Its deterministic derivative bound remains $O_K(L)$.

Applying conditional Minkowski to the discrepancy integral now gives

\[
\left(\mathbb E\!\left[
\left\|\mathsf M_{L,\delta}
-c_\delta^{-1}\int f_\delta D\,d\nu\right\|^2
\mid\mathcal F_q\right]\right)^{1/2}
\leq C\left[\frac1{L\delta}+\frac1{\sqrt L}+\frac qL\right].
\tag{18}
\]

Together with the conditional version of (9), this proves (14). The angular-window version has the same estimate, with normalized counting weights $2\pi(L\delta)^{-1}\phi((\theta_a-\theta_0)/\delta)$; the Cauchy measure becomes $|d\theta|/(2\pi)$ exactly.

For any $\mathcal F_q$-measurable matrix $K$ with a finite second moment, conditional expectation consequently gives

\[
\boxed{
\left\|\operatorname{tr}\!\left[(\mathsf M_{L,\delta}-I_3/3)K\right]\right\|_2
\leq C\left[\varepsilon_{L,\delta}^{\rm bd}+\frac qL\right]
\|K\|_{L^2(\mathrm{HS})},
}
\tag{19}
\]

where $(\varepsilon_{L,\delta}^{\rm bd})^2$ denotes the right side of (12), with its constant enlarged if necessary. The notation distinguishes the explicit deterministic upper bound from the actual unconditional second moment $\varepsilon_{L,\delta}^2$. For packets one can avoid the worst-case prefix bound $|y_q|\leq q$, as shown next. The separate uniform space-time transport estimate is recorded in [the shrinking-window transport calculation](shrinking-window-transport.md).

## A packet with its spectral label retained

Keeping the label dependence of the spatial martingale gives a stronger packet estimate than freezing all rotations at the center label. Let $h=(h_0,\ldots,h_{q-1})$ be a deterministic scalar packet with $q\leq L/4$. Reanchor the ring at the beginning of its support, and set

\[
S_j(\theta)=C_\theta(n_{j-1})\cdots C_\theta(n_0),
\qquad O_j(\theta)=\operatorname{Ad}S_j(\theta),
\qquad O_0=I_3.
\tag{20}
\]

The rotation $O_j$ and its label derivative are $\mathcal F_j$-measurable. Introduce the matrix-valued packet

\[
K_h(\theta)=\sum_{j<q}h_j
\bigl(O_j(\theta)^{\mathsf T}n_j\bigr)
\bigl(O_j(\theta)^{\mathsf T}e_z\bigr)^{\mathsf T}.
\tag{21}
\]

Both $K_h$ and $\partial_\theta K_h$ are sums of martingale differences: each summand, including after differentiation, is linear in the fresh uniform spin $n_j$ with coefficients determined by the preceding spins. Orthogonality of distinct increments gives

\[
\boxed{
\mathbb E\|K_h(\theta)\|_{\rm HS}^2=\|h\|_{\ell^2}^2,
\qquad
\|\partial_\theta K_h(\theta)\|_2
\leq C\left(\sum_{j<q}j|h_j|^2\right)^{1/2}
\leq C\sqrt q\|h\|_{\ell^2}.
}
\tag{22}
\]

For the derivative estimate, the exact differentiated-product identity gives $\|\partial_\theta O_j\|\leq C|Y_j(\theta)|$. The transported prefix spins are iid, so $\mathbb E|Y_j|^2=j$. Each differentiated tensor increment is bounded by $C|h_j||Y_j|$, and its conditional mean is zero. This proves the second estimate in (22) without replacing $|Y_j|$ by its deterministic upper bound $j$.

There are also fourth-moment bounds

\[
\boxed{
\mathbb E|Y_q(\theta)|^4\leq Cq^2,
\qquad
\mathbb E\|K_h(\theta)\|_{\rm HS}^4\leq C\|h\|_{\ell^2}^4.
}
\tag{22a}
\]

The first is the usual fourth-moment expansion of an iid centered bounded vector sum. The second follows just as directly: each tensor increment has deterministic norm $|h_j|$ and is conditionally symmetric under $n_j\mapsto-n_j$. In the expansion of the fourth power of the Hilbert-space norm, the odd increment terms vanish and the remaining mixed terms are bounded by $6|h_j|^2\|K_{h,<j}\|^2$. Iteration and the first equality in (22) prove (22a). The same argument applies to complex coefficients by viewing complex matrices as a real Hilbert space.

Finally,

\[
\operatorname{tr}K_h(\theta)=N_h:=\sum_{j<q}h_jn_j^z
\tag{23}
\]

for every label, so no approximation of the physical packet is introduced by its rotated representation.

For a nonnegative smooth normalized angular filter $w_\delta(\theta)=\delta^{-1}\phi((\theta-\theta_0)/\delta)$, define the continuum packet source

\[
P_h=3\int w_\delta(\theta)
\operatorname{tr}\bigl[D(U_L(\theta))K_h(\theta)\bigr]\,d\theta.
\tag{24}
\]

Equation (23) expresses $P_h-N_h$ as the same integral with $D$ replaced by $X=D-I_3/3$. For every pair of labels, the two factors $K_h$ are $\mathcal F_q$-measurable. Condition the dyad product on $\mathcal F_q$ and apply (1) entry by entry. Cauchy–Schwarz and (22) bound $\mathbb E[\|K_h(\theta)\|\|K_h(\phi)\|]$ by $\|h\|_{\ell^2}^2$. The same Gaussian-window integration as in (9) therefore proves

\[
\boxed{
\|P_h-N_h\|_2^2
\leq C\left[
\frac1{\sqrt L\delta}+\delta\sqrt{\log(e+L)}+L^{-M}\right]
\|h\|_{\ell^2}^2.
}
\tag{25}
\]

This step uses the conditional two-angle bound itself, not just the conditional one-window frame estimate (14).

The actual pole source is

\[
Z_h=3\sum_a b_a\operatorname{tr}\bigl[D(U_L(\theta_a))K_h(\theta_a)\bigr],
\qquad b_a=\frac{2\pi}{L}w_\delta(\theta_a).
\tag{26}
\]

Since $m_{a,j}=O_j(\theta_a)m_{a,0}$, this is exactly $\sum_jh_jY_{L,j}^z$, where $Y_{L,j}=3\sum_ab_am_{a,j}m_{a,j}^{\mathsf T}n_j$ is the local norming source. To compare (26) and (24), apply the pathwise counting-discrepancy bound to $w_\delta\operatorname{tr}(DK_h)$. Its three derivative terms are

\[
w_\delta'\operatorname{tr}(DK_h),\qquad
w_\delta\operatorname{tr}(D'K_h),\qquad
w_\delta\operatorname{tr}(DK_h').
\]

Bound the first and third using boundedness of $D$ and (22). For the second, condition on $\mathcal F_q$ and use (17); this is valid because $K_h$ is measurable with respect to that prefix. Conditional moment control supplies

\[
\mathbb E[\|D'(\theta)\|^2\mid\mathcal F_q]
\leq C\bigl(L+|Y_q(\theta)|^2\bigr),
\qquad
\|D'(\theta)K_h(\theta)\|_2
\leq C\sqrt{L+q}\|h\|_{\ell^2}.
\tag{27}
\]

The first bound retains $|y_q|^2=|Y_q|^2$ in (16) before it is bounded by $q^2$. For the second, multiply this conditional bound by $\|K_h\|^2$ and average. Cauchy–Schwarz and (22a) give $\mathbb E[|Y_q|^2\|K_h\|^2]\leq Cq\|h\|_{\ell^2}^2$. The angular and real-label derivatives differ by bounded nonzero factors on the compact support.

Since $\|w_\delta'\|_1=O(\delta^{-1})$ and $\|w_\delta\|_1=1$, Minkowski's inequality gives the random-pole error

\[
\boxed{
\|Z_h-P_h\|_2
\leq C\left[\frac1{L\delta}+\frac1{\sqrt L}+\frac{\sqrt q}L\right]
\|h\|_{\ell^2}.
}
\tag{28}
\]

Combining (25) and (28) yields

\[
\boxed{
\|Z_h-N_h\|_2
\leq C\varepsilon_{L,\delta}^{\rm bd}\|h\|_{\ell^2},
\qquad q\leq L/4.
}
\tag{29}
\]

No packet-length factor or spatial-freezing error remains. For all sufficiently large $L$, partition any full-ring packet into at most five contiguous intervals of length at most $L/4$. Apply (29) to each interval after a cyclic reanchoring. The local pole source in (26) is invariant under this change of reference cut. The triangle inequality and $\sum_{b\leq5}\|h^{(b)}\|_{\ell^2}\leq\sqrt5\|h\|_{\ell^2}$ extend the same estimate, with a universal larger constant, to every deterministic packet on the ring.

Choosing $\delta=(L\log(e+L))^{-1/4}$ therefore gives the uniform source-map bound

\[
\boxed{
\sup_{\substack{h\in\mathbb C^L\\\|h\|_{\ell^2}=1}}
\|Z_h-N_h\|_2
\leq C\left(\frac{\log(e+L)}L\right)^{1/8}
\longrightarrow0.
}
\tag{30}
\]

The estimate concerns the actual spin-and-pole ensemble. It remains valid for deterministic complex packets by conjugating the second factor in the second-moment calculation. In particular, the normalized full-ring Fourier packets are covered uniformly in momentum. The supremum in (30) is over deterministic packets outside the expectation; it does not assert a bound on the expectation of a pathwise supremum.

The corresponding same-ring covariance and bounded temporal spectral-test errors are uniform over all physical times by stationarity and the Koopman operator norm bound. With the normalization $X_h=\sqrt3N_h$ and $\widetilde X_h=\sqrt3Z_h$, one has $\|X_h\|_2=\|h\|_{\ell^2}$ and, writing $e_h=\|\widetilde X_h-X_h\|_2$,

\[
\sup_t\left|
\langle\widetilde X_h,U_t^{(L)}\widetilde X_h\rangle
-\langle X_h,U_t^{(L)}X_h\rangle\right|
\leq e_h(2\|h\|_{\ell^2}+e_h).
\tag{31}
\]

The same right side bounds total variation between their positive temporal spectral measures. Thus no packet-support or time restriction is needed for source replacement within the same ring. The estimate supplies neither a growing-time thermodynamic approximation nor the KPZ profile of those measures.
