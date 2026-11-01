# The physical current contact of a transported spin source

Date: 2026-11-01. Status: exact static-current pairing and weak generator identity for the selected stationary Ishimori chain, not independently reviewed. No numerical computation was performed.

A geometrically weighted transported-spin source retains a nonvanishing physical-spin component on the spatial scale $\lambda^2$. Its exact signed physical-current contact gives a projected frequency of order $k/\lambda$, hence order $\lambda^{-3}$ when $k\asymp\lambda^{-2}$. This is an identity involving the actual spin Hilbert space, rather than a sum of one-pole conditional-projection measures. It does not bound the full source's temporal spectral width. The generator is generally only in $L^q$, $q<2$, so the projection below is explicitly a weak one-spin projection.

A spatial difference of the source gives a sharper formulation: it equals the physical spin plus an orthogonal correction, is exactly white across distinct lattice sites in equilibrium, and has an explicit mixed-label Gram kernel. Its full weak generator Gram has range one in the lattice index. The same-label temporal form can therefore be evaluated beyond the one-spin projection.

## Weighted physical source

Use the selected stationary chain with iid uniform $n_j\in S^2$ and clock $\kappa>0$:

\[
\mathsf A n_j=\kappa(g_j-g_{j-1}),
\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

This convention places $g_j$ on the bond to the right of $j$. Its relation to the left-bond convention in [the transported-source time law](transported-source-time-law.md) is $g_j=G_{j+1}$.

For a deterministic real $\lambda$, set

\[
\theta_\lambda=\pi-2\arctan\lambda,
\quad C_j=\cos(\theta_\lambda/2)I
-i\sin(\theta_\lambda/2)n_j\cdot\sigma,
\quad
\rho_\lambda=\frac{1+2\cos\theta_\lambda}{3}
=1-\frac4{3(1+\lambda^2)}.
\]

Let $U_{j,r}=C_{j+r-1}\cdots C_j$, with $U_{j,0}=I$, and define

\[
X_{j,r}\cdot\sigma=U_{j,r}^\dagger(n_{j+r}\cdot\sigma)U_{j,r},
\qquad
V_j(\lambda,\zeta)=\sum_{r=0}^\infty\zeta^rX_{j,r},
\qquad 0<\zeta<1.
\tag{2}
\]

The series is pointwise absolutely convergent and bounded by $(1-\zeta)^{-1}$. It is a measurable observable of the physical half-chain. At fixed $\lambda$, the transported spins $X_{j,r}$ are exactly iid uniform, so

\[
\mathbb EV_j=0,
\qquad
\mathbb E|V_j|^2=\frac1{1-\zeta^2}.
\tag{3}
\]

The one-spin projection $P_1$ is the orthogonal projection in physical $L^2$ onto the closed linear span of all $n_r^\alpha$. Sequential fresh-spin conditioning gives

\[
\boxed{
P_1V_j(\lambda,\zeta)
=\sum_{r=0}^\infty(\zeta\rho_\lambda)^r n_{j+r}.
}
\tag{4}
\]

Consequently

\[
\frac{\|P_1V_j\|_2^2}{\|V_j\|_2^2}
=\frac{1-\zeta^2}{1-\zeta^2\rho_\lambda^2}.
\tag{5}
\]

For the joint scaling

\[
\lambda=\Lambda/\delta,
\qquad \zeta=e^{-\nu\delta^2},
\qquad \Lambda\ne0,\quad \nu>0,
\tag{6}
\]

the fraction in (5) tends to

\[
\frac{\nu}{\nu+4/(3\Lambda^2)}>0.
\tag{7}
\]

Thus the normalization $\sqrt{1-\zeta^2}\,V_j$ has unit vector variance and retains an order-one physical-spin projection in this regime. The source does not suffer the coherent random-pole divergence of [the norming-source sum](norming-source-coherence.md).

## Exact current pairing

First take the finite sum $Y_{j,N}=\sum_{r<N}X_{j,r}$. For every bond $j+r$ and Cartesian components $\alpha,\beta$,

\[
\boxed{
\mathbb E[g_{j+r}^\alpha Y_{j,N}^\beta]
=-\frac{\sin\theta_\lambda}{3}\rho_\lambda^r
\delta_{\alpha\beta},
\qquad 0\leq r\leq N-2,
}
\tag{8}
\]

and the pairing is zero on every other bond. These expectations exist because $g_j\in L^q$ for every $q<2$ and $Y_{j,N}$ is bounded.

Only $X_{j,r+1}$ contributes to (8). A later transported spin averages to zero conditional on its past, whereas for an earlier one the fresh right endpoint of $g_{j+r}$ makes the current average zero. The retained term has $r$ preceding independent rotations, whose mean adjoint is $\rho_\lambda^r I_3$. For the two remaining independent spins $a,b$, the single-site rotation is

\[
\operatorname{Ad}(C(a)^\dagger)b
=\cos\theta_\lambda\,b
-\sin\theta_\lambda\,a\times b
+(1-\cos\theta_\lambda)(a\cdot b)a.
\]

Therefore

\[
\frac{a\times b}{1+a\cdot b}\cdot
\operatorname{Ad}(C(a)^\dagger)b
=-\sin\theta_\lambda(1-a\cdot b).
\]

Its expectation is $-\sin\theta_\lambda$. Global rotational invariance supplies the component factor $\delta_{\alpha\beta}/3$, proving (8). This cancellation uses the orientation of the transported spin; replacing it by a norm or by independently averaged azimuths loses the sign and the spectral factor.

Summing with geometric coefficients gives the half-chain source contact

\[
\boxed{
\mathbb E[g_{j+r}^\alpha V_j^\beta]
=-\frac{\zeta\sin\theta_\lambda}{3}
(\zeta\rho_\lambda)^r\delta_{\alpha\beta},
\qquad r\geq0,
}
\tag{9}
\]

and zero for $r<0$.

## Weak one-spin generator identity

The source lies in the $L^q$ generator domain for every $1<q<2$. One way to see this is the Abel identity

\[
V_j=(1-\zeta)\sum_{N\geq1}\zeta^{N-1}Y_{j,N}.
\tag{10}
\]

The covariant time equation in [the transported-source note](transported-source-time-law.md) bounds $\|\mathsf AY_{j,N}\|_q$ by $C_q\kappa[1+\sqrt{N/(1+\lambda^2)}]$. Hence the series in (10) converges in the graph norm at fixed $\lambda,\zeta$. This does not assert an $L^2$ generator domain.

Define the weak one-spin component of $\mathsf AV_j$ by its pairings with the bounded coordinates $n_r^\alpha$. Those coefficients below are square summable, and so define a unique vector in the one-spin subspace even if $\mathsf AV_j\notin L^2$. Stationarity and the $L^q$ generator identity justify integration by parts:

\[
\mathbb E[n_r^\alpha\mathsf AV_j^\beta]
=-\kappa\mathbb E[(g_r^\alpha-g_{r-1}^\alpha)V_j^\beta].
\tag{11}
\]

Write $[\mathsf AV_j]_1$ for this weak component. Equations (4) and (9) yield

\[
\boxed{
[\mathsf AV_j]_1
=v_\lambda\zeta\left(P_1V_j-P_1V_{j+1}\right),
\qquad
v_\lambda=\kappa\sin\theta_\lambda
=\frac{2\kappa\lambda}{1+\lambda^2}.
}
\tag{12}
\]

For the finite source the corresponding identity is

\[
[\mathsf AY_{j,N}]_1
=v_\lambda\left[
\sum_{r=0}^{N-2}\rho_\lambda^r n_{j+r}
-\sum_{r=1}^{N-1}\rho_\lambda^{r-1}n_{j+r}
\right].
\tag{13}
\]

At $N=1$ this is zero, consistently with the absence of a one-spin component in the physical current. The source's nonlinear spin components are essential to (12): the ordinary one-spin generator form $\mathbb E[n_r^\alpha\mathsf An_s^\beta]$ is identically zero.

## Momentum and the cubic clock

Define the absolutely convergent mixed spatial transforms

\[
d_{\lambda,\zeta}(k)
=3\sum_{r\in\mathbb Z}e^{-ikr}\mathbb E[n_r^zV_0^z],
\]

\[
h_{\lambda,\zeta}(k)
=3\sum_{r\in\mathbb Z}e^{-ikr}\mathbb E[g_r^zV_0^z],
\qquad
a_{\lambda,\zeta}(k)
=3\sum_{r\in\mathbb Z}e^{-ikr}\mathbb E[n_r^z\mathsf AV_0^z].
\]

Equations (4), (9), and (12) give

\[
\boxed{
d_{\lambda,\zeta}(k)=\frac1{1-\zeta\rho_\lambda e^{-ik}},
\quad
h_{\lambda,\zeta}(k)=-\zeta\sin\theta_\lambda\,d_{\lambda,\zeta}(k),
\quad
\frac{a_{\lambda,\zeta}(k)}{d_{\lambda,\zeta}(k)}
=v_\lambda\zeta(1-e^{-ik}).
}
\tag{14}
\]

No temporal limit is taken in this identity. With (6) and $k=\delta^2p$, it implies

\[
\delta^2d_{\Lambda/\delta,e^{-\nu\delta^2}}(\delta^2p)
\longrightarrow\frac1{\nu+4/(3\Lambda^2)+ip},
\]

\[
\boxed{
\delta^{-3}
\frac{a_{\Lambda/\delta,e^{-\nu\delta^2}}(\delta^2p)}
{d_{\Lambda/\delta,e^{-\nu\delta^2}}(\delta^2p)}
\longrightarrow\frac{2i\kappa p}{\Lambda}.
}
\tag{15}
\]

The spatial range and signed projected drift therefore exhibit the $\delta^{-2}$ length and $\delta^{-3}$ time combination within an explicit source calculation. The real part of the finite-$\delta$ ratio in (14) is permitted: this is a mixed source pairing, not an eigenvalue of a skew-adjoint generator. Its leading scaled limit is imaginary, as shown in (15).

## Spatially compensated source

Define the actual physical-space observable

\[
W_j(\lambda,\zeta)
=V_j(\lambda,\zeta)-\zeta\rho_\lambda V_{j+1}(\lambda,\zeta).
\tag{15a}
\]

Let $R_\lambda(n)=\operatorname{Ad}(C_\lambda(n)^\dagger)$, a rotation through $-\theta_\lambda$. The recursion for the transported sum gives

\[
V_j=n_j+\zeta R_\lambda(n_j)V_{j+1},
\qquad
\boxed{W_j=n_j+\zeta[R_\lambda(n_j)-\rho_\lambda I]V_{j+1}.}
\tag{15b}
\]

Conditional on all spins strictly to the right of $j$, the remaining $n_j$ is uniform and $\mathbb E R_\lambda(n_j)=\rho_\lambda I$. Hence $W_j$ has conditional mean zero. It is a reverse martingale difference, which immediately gives zero covariance between distinct sites for every pair of spectral labels. Moreover,

\[
\boxed{
P_1W_j(\lambda,\zeta)=n_j,
\qquad
[\mathsf AW_j(\lambda,\zeta)]_1
=\zeta v_\lambda(n_j-n_{j+1}).
}
\tag{15c}
\]

The complete same-site Gram is also explicit. Set

\[
\rho_{\lambda\mu}
=\frac{1+2\cos(\theta_\lambda-\theta_\mu)}3,
\qquad D_{\lambda\mu}=1-\zeta^2\rho_{\lambda\mu},
\]

\[
\Gamma_{\lambda\mu}
=\frac{1-\zeta^2\rho_\lambda\rho_\mu}
{1-\zeta^2\rho_{\lambda\mu}}.
\]

The deterministic-parameter transported covariance gives $\mathbb E[V_{j+1}(\lambda)\cdot V_{j+1}(\mu)]=D_{\lambda\mu}^{-1}$. Since the tail is independent of $n_j$, substitute (15b) and use

\[
\mathbb E[(R_\lambda-\rho_\lambda I)^T(R_\mu-\rho_\mu I)]
=(\rho_{\lambda\mu}-\rho_\lambda\rho_\mu)I.
\]

This proves the exact white spatial law

\[
\boxed{
\mathbb E[W_j^\alpha(\lambda,\zeta)W_l^\beta(\mu,\zeta)]
=\frac{\delta_{jl}\delta_{\alpha\beta}}3\Gamma_{\lambda\mu}.
}
\tag{15d}
\]

In particular, $\Gamma-1$ is a positive kernel: it is the Gram kernel of the actual orthogonal corrections $W_j-n_j$. The Fourier Gram is $\Gamma/3$ at every momentum. For the unsubtracted $V$ source this is equivalent to

\[
3\sum_r e^{-ikr}\mathbb E[V_0^z(\lambda)V_r^z(\mu)]
=\frac{\Gamma_{\lambda\mu}}
{(1-\zeta\rho_\lambda e^{-ik})(1-\zeta\rho_\mu e^{ik})}.
\tag{15e}
\]

Thus the one-spin fraction (5) is also the exact fraction in every momentum fiber, rather than only at a single cut.

For $\lambda=\Lambda/\delta$, $\mu=M/\delta$, and the common regulator in (6), write $u=\Lambda^{-1}$ and $v=M^{-1}$. Then

\[
\boxed{
\Gamma_{\Lambda/\delta,M/\delta}
\longrightarrow
\Gamma_\nu(u,v)
=\frac{2\nu+\tfrac43(u^2+v^2)}
{2\nu+\tfrac43(u-v)^2}
=1+\frac{\tfrac83uv}{2\nu+\tfrac43(u-v)^2}.
}
\tag{15f}
\]

This finite positive Gram is an explicit static input for a multi-label physical resolvent trial. No closure of the corresponding time evolution has been assumed.

## Range-one weak temporal form

The compensated source and its generator lie in $L^q$, $q<2$, and the source is bounded at every fixed $\zeta<1$. Thus the mixed form $\mathbb E[W_j(\lambda)\cdot\mathsf AW_l(\mu)]$ is well defined. It vanishes when $|j-l|>1$. Indeed, $\mathsf AW_l$ depends only on spins with indices at least $l-1$. If $l\geq j+2$, condition on the future of $j$ and use the martingale difference in (15b). For the other ordering, apply skew symmetry of the stationary generator first.

Only the nearest-neighbor and on-site coefficients are required. For the left neighbor define

\[
C_-(\lambda,\mu)
=\mathbb E[W_{-1}(\lambda)\cdot\mathsf AW_0(\mu)].
\]

The only part of $\mathsf AW_0$ that depends on $n_{-1}$ is the action of that boundary bond on $n_0$. Set $a=n_{-1}$, $n=n_0$, and $\delta n=\kappa n\times a/(1+a\cdot n)$. The independent shared tail has covariance $I/(3D_{\lambda\mu})$. Substituting the two recursions (15b) therefore gives

\[
C_-(\lambda,\mu)
=\kappa\zeta\sin\theta_\lambda
+\frac{\zeta^3}{3D_{\lambda\mu}}\,
\mathbb E_{a,n}\operatorname{tr}\left[
R_\lambda(n)^T(R_\lambda(a)^T-\rho_\lambda I)
D_nR_\mu(n)[\delta n]\right].
\tag{15g}
\]

The remaining integral is elementary. The $\rho_\lambda I$ part has zero trace because changing the common axis transversely has zero first derivative in the trace of two rotations about that axis. To evaluate the other part, put $x=a\cdot n$, $u_\lambda=\cos(\theta_\lambda/2)$, and $s_\lambda=\sin(\theta_\lambda/2)$. The scalar quaternion of $R_\lambda(a)^T R_\mu(n)R_\lambda(n)^T$ is

\[
q_0=u_\mu(u_\lambda^2-s_\lambda^2x)
+u_\lambda s_\lambda s_\mu(1+x).
\]

Varying only the middle axis gives $\delta q_0=\kappa s_\lambda^2s_\mu(1-x)$. The rotation trace is $4q_0^2-1$, so its derivative is $8q_0\delta q_0$. Average $x$ uniformly on $[-1,1]$ and use $u_\lambda=\lambda/\sqrt{1+\lambda^2}$, $s_\lambda=(1+\lambda^2)^{-1/2}$. This yields

\[
B_{\lambda\mu}
:=\mathbb E_{a,n}\operatorname{tr}[\cdots]
=\frac{8\kappa}{3}
\frac{\mu(3\lambda^2+1)+2\lambda}
{(1+\lambda^2)^2(1+\mu^2)},
\]

\[
\boxed{
C_-(\lambda,\mu)
=\kappa\zeta\sin\theta_\lambda
+\frac{\zeta^3B_{\lambda\mu}}{3D_{\lambda\mu}}.
}
\tag{15h}
\]

Skew symmetry and translation determine the other neighbor. The same-label on-site term vanishes by skew symmetry, giving the full same-label weak temporal form

\[
\boxed{
\sum_r e^{-ikr}\mathbb E[W_0(\lambda)\cdot\mathsf AW_r(\lambda)]
=-2i\sin k\left[
\frac{2\kappa\zeta\lambda}{1+\lambda^2}
+\frac{8\kappa\zeta^3\lambda}
{3(1-\zeta^2)(1+\lambda^2)^2}\right].
}
\tag{15i}
\]

This evaluates the entire diagonal source form, not just its physical-spin projection. At $k=\delta^2p$ with (6), its ratio to the source norm $\Gamma_{\lambda\lambda}$ is of order $\delta^3$.

## Full mixed weak temporal form

The on-site coefficient can also be evaluated. Write $\beta_\lambda=\sin\theta_\lambda$ and $K_{\lambda\mu}=\rho_{\lambda\mu}-\rho_\lambda\rho_\mu$. Introduce the unmodified-source form

\[
I_{\lambda\mu}
=\mathbb E[V_0(\lambda)\cdot\mathsf AV_0(\mu)].
\]

Its exact value is

\[
\boxed{
I_{\lambda\mu}
=\frac{\kappa\left[
\zeta(\beta_\mu-\beta_\lambda)
+\zeta^2(\beta_\lambda\rho_\mu-\beta_\mu\rho_\lambda)
\right]}{D_{\lambda\mu}}.
}
\tag{15j}
\]

For completeness, this is a two-spin reduction, not a temporal closure. Put $a=n_0$, $b=n_1$, $T_\lambda=V_2(\lambda)$, and $P_\lambda=R_\lambda(a)R_\lambda(b)$. Then

\[
V_0(\lambda)=a+\zeta R_\lambda(a)b+\zeta^2P_\lambda T_\lambda.
\]

The bond $(0,1)$ acts by $\dot a=\kappa g$, $\dot b=-\kappa g$, where $g=a\times b/(1+a\cdot b)$. The part without $T$ gives the numerator of (15j). The quadratic tail term vanishes pointwise: the bond rotates both spins about $a+b$, while each quaternion vector of $P_\lambda$ lies in the plane spanned by $a+b$ and $a\times b$. The derivative of one such vector is perpendicular to that plane, and hence $\operatorname{tr}(P_\lambda^T\dot P_\mu)=0$. The remaining bonds contribute $\zeta^2\rho_{\lambda\mu}I_{\lambda\mu}$ by averaging the independent first spin. Moving this term to the left proves (15j). The bond immediately to the left averages to zero in this unmodified-source calculation.

For the compensated source use

\[
Q_\lambda=[R_\lambda(a)-\rho_\lambda I]R_\lambda(b),
\qquad
W_0(\lambda)
=a+\zeta[R_\lambda(a)-\rho_\lambda I]b+\zeta^2Q_\lambda T_\lambda.
\]

The same decomposition gives the on-site form

\[
\boxed{
\begin{aligned}
C_0(\lambda,\mu)
:={}&\mathbb E[W_0(\lambda)\cdot\mathsf AW_0(\mu)]\\
={}&\kappa\zeta(\beta_\mu-\beta_\lambda)
+\zeta^2K_{\lambda\mu}I_{\lambda\mu}
+\frac{\zeta^4}{3D_{\lambda\mu}}
(\rho_\lambda B_{\mu\lambda}-\rho_\mu B_{\lambda\mu}).
\end{aligned}
}
\tag{15k}
\]

The finite two-spin part now reduces to the first term. The future bonds give the second term because $\mathbb E[(R_\lambda-\rho_\lambda I)^T(R_\mu-\rho_\mu I)]=K_{\lambda\mu}I$. For the last term expand the bond derivative of $Q_\mu$. The uncompensated product term has zero trace as in the proof of (15j), and the only surviving triple-rotation terms are those already evaluated in (15g). Their sum is $\rho_\lambda B_{\mu\lambda}-\rho_\mu B_{\lambda\mu}$; the factor $1/(3D_{\lambda\mu})$ is the shared tail covariance. Every term in (15k) is antisymmetric under exchanging the two labels, as required by stationarity.

Use the Fourier convention

\[
H_{\lambda\mu}(k)
=\sum_r e^{-ikr}
\mathbb E[W_0(\lambda)\cdot\mathsf AW_r(\mu)].
\]

The range-one result and skew symmetry give the complete kernel

\[
\boxed{
H_{\lambda\mu}(k)
=C_0(\lambda,\mu)
+e^{-ik}C_-(\lambda,\mu)
-e^{ik}C_-(\mu,\lambda).
}
\tag{15l}
\]

At zero momentum this simplifies to

\[
\boxed{
H_{\lambda\mu}(0)
=\frac{8\kappa\zeta^3}
{3D_{\lambda\mu}(1+\lambda^2)(1+\mu^2)}
\left[
\lambda\rho_\mu(1-\zeta\rho_\lambda)
-\mu\rho_\lambda(1-\zeta\rho_\mu)
\right].
}
\tag{15m}
\]

In checking the simplification, one may use

\[
K_{\lambda\mu}
=\frac{8(1+3\lambda\mu)}{9(1+\lambda^2)(1+\mu^2)}.
\]

There is a genuine mixed-label antisymmetric term at zero momentum. It must not be set to zero merely because the physical total spin is conserved.

The entire form, including that residual, nevertheless has a cubic scaling limit. With (6), $\mu=M/\delta$, $k=\delta^2p$, $u=\Lambda^{-1}$, $v=M^{-1}$, and $D_0=2\nu+4(u-v)^2/3$,

\[
\boxed{
\delta^{-3}H_{\Lambda/\delta,M/\delta}(\delta^2p)
\longrightarrow
\mathcal R_\nu(u,v)
-i\kappa p(u+v)[1+\Gamma_\nu(u,v)],
}
\tag{15n}
\]

\[
\boxed{
\mathcal R_\nu(u,v)
=\frac{8\kappa uv(u-v)}{3D_0}
\left(\frac43uv-\nu\right).
}
\tag{15o}
\]

For example, $\delta^{-1}C_-(\Lambda/\delta,M/\delta)\to\kappa u(1+\Gamma_\nu)$, while the leading opposite-neighbor antisymmetry is canceled by the leading on-site term. The remainder in (15m) is of order $\delta^3$ and produces (15o). Thus the slow order of the mixed form is a calculated cancellation, rather than an inference from the physical-spin contact.

The limiting kernel is skew Hermitian: $\mathcal R_\nu$ is real and antisymmetric, whereas $\Gamma_\nu$ is real and symmetric. For equal labels, the normalized limit specializes to

\[
\delta^{-3}\frac{H_{\Lambda/\delta,\Lambda/\delta}(\delta^2p)}
{\Gamma_{\Lambda/\delta,\Lambda/\delta}}
\longrightarrow
-\frac{4i\kappa p}{\Lambda}
\frac{1+2/(3\nu\Lambda^2)}{1+4/(3\nu\Lambda^2)}.
\tag{15p}
\]

The physical spin corresponds to the limit $u=0$: at fixed regulator $W_j(\lambda,\zeta)\to n_j$ in $L^2$ as $|\lambda|\to\infty$, and the limiting kernels give $\Gamma_\nu(0,v)=1$, $\mathcal R_\nu(0,v)=0$. The remaining coupling is $-2i\kappa pv$, consistently with (15c). This explicitly retains the conserved spin at zero momentum.

At fixed parameters the weak form is also a genuine signed temporal first-moment form. Indeed the source is bounded and its derivative is in weak $L^2$, by (10) and the bound in [the transported-source time law](transported-source-time-law.md). Time integration and the bounded source give a squared increment bounded by $C t^2\log(e+|t|^{-1})$ near zero, with parameter-dependent constants. Its positive temporal spectral measure therefore has every absolute moment of order less than two. Polarization identifies the derivatives above with the signed first-moment forms. None of this gives a uniform second moment or a narrow positive frequency measure on the scale $\delta^3$; a small signed mean can coexist with substantial positive weight at much larger positive and negative frequencies.

## Opposite spectral parameter

The source can be separated into

\[
V_j^{\mathrm e}=\frac{V_j(\lambda,\zeta)+V_j(-\lambda,\zeta)}2,
\qquad
V_j^{\mathrm o}=\frac{V_j(\lambda,\zeta)-V_j(-\lambda,\zeta)}2.
\tag{16}
\]

Because $\rho_\lambda$ is even and $v_\lambda$ is odd,

\[
P_1V_j^{\mathrm e}=P_1V_j(\lambda,\zeta),
\quad P_1V_j^{\mathrm o}=0,
\quad [\mathsf AV_j^{\mathrm e}]_1=0,
\quad
[\mathsf AV_j^{\mathrm o}]_1=v_\lambda\zeta(P_1V_j-P_1V_{j+1}).
\tag{17}
\]

Thus the current couples the physical spin to an initially orthogonal odd source. Vanishing of the even source's one-spin generator component does not make that source conserved.

This is not a small decomposition at the scale (6). The deterministic-parameter covariance in [the thermodynamic source note](thermodynamic-norming-source.md) gives

\[
\mathbb E[V_j(\lambda,\zeta)\cdot V_j(-\lambda,\zeta)]
=\frac1{1-\zeta^2\rho_{\pm}},
\qquad
\rho_{\pm}=1-\frac{16\lambda^2}{3(1+\lambda^2)^2}.
\tag{18}
\]

Therefore

\[
\|V_j^{\mathrm e,\mathrm o}\|_2^2
=\frac12\left[
\frac1{1-\zeta^2}\ \pm\ \frac1{1-\zeta^2\rho_{\pm}}\right].
\tag{19}
\]

Both squared norms are of order $\delta^{-2}$ in (6). Opposite-parameter averaging cancels the displayed weak drift, but retains a finite nonlinear sector after variance normalization.

## Remaining dynamical estimate

The available full-source estimate from the covariant time law gives only

\[
\left\|\mathsf A\bigl(\sqrt{1-\zeta^2}\,V_j\bigr)\right\|_{2,\infty}
\leq C\kappa\left[(1+\lambda^2)^{-1/2}+\sqrt{1-\zeta}\right].
\tag{20}
\]

It follows by applying the weak-$L^2$ Banach norm to (10) and summing $\sqrt N$. In (6) its right side is of order $\delta$, whereas the signed physical component in (15) has frequency scale $\delta^3$. The two powers between these statements are an unresolved dynamical cancellation, not a proved separation of the entire source spectrum.

The subsequent [compensated-source current calculation](compensated-source-current.md) combines neighboring martingale anchors before truncating the singular current. It improves the positive packet control to frequencies above $\delta^2\sqrt{\log(1/\delta)}$, but remains vacuous at $\delta^3$. The [force calculation](compensated-source-force.md) resolves an explicit high-angular-harmonic sector outside the entire translated source span and proves that same-cut label averaging cannot eliminate its generator singularity. These are estimates of the actual source and its complement, not consequences of the signed kernel alone.

The [closed-form resolvent calculation](transported-form-resolvent.md) realizes the continuum static and weak temporal kernels as a specified selfadjoint interface model. That closure is solvable and has a different profile even after its regulator is tuned to a cubic clock. It therefore cannot be inserted as the physical limiting generator without determining the complementary response.

The compensated source improves the structural information: (15d) gives its complete static Gram, and (15l)–(15o) evaluate its entire mixed weak temporal form with the cubic clock. To obtain an actual slow physical mode one still must control the complementary source dynamics, including the left-frame rotation and transported endpoint currents. The positive spectral width, or equivalently the Schur-complement memory outside this source span, is not determined by a signed first-moment form. Discarding that complement or identifying the form kernel with a closed dynamical generator would assume the missing estimate. The stationary KPZ profile and the fundamental-to-giant comparison remain unproved.
