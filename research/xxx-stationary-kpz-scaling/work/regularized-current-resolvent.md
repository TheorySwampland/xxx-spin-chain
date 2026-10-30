# Long-time current regularization and a spin-resolvent bound

Date: 2026-10-29. Status: analytic dynamical estimate for the explicit unit-label regularized flow, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Let \(G_1(t)\) be the [closed unit-label rapidity flow](regularized-rapidity-flow.md), and let \(J(u)\) be its centered spatial current at a fixed physical cut. The instantaneous current has infinite variance, but its actual time integral

\[
I_T(u)=\int_0^T G_1(t)J(u)\,dt
\]

is square integrable. More precisely,

\[
\boxed{
\|I_T(u)\|_2^2\leq C T\sqrt{\log(e+T)},
\qquad T\geq2,
}
\tag{1}
\]

with a constant independent of the physical cut. The integral is first defined in \(L^q\), \(1<q<2\), and the estimate proves the additional \(L^2\) regularity. It uses the exact auxiliary-index continuity equation and the product equilibrium law of sequential carriers; it assumes no temporal mixing estimate.

Consequently the Laplace-regularized point current is a genuine Hilbert-space vector:

\[
\boxed{
J_z:=z\int_0^\infty e^{-zT}I_T\,dT\in L^2(\gamma),
\qquad
\|J_z\|_2\leq
Cz^{-1/2}\bigl[\log(e+z^{-1})\bigr]^{1/4},
\quad0<z\leq1.
}
\tag{2}
\]

For the normalized physical-spin Fourier covariance \(F_1(k,T)\) of this regularized flow and its Laplace transform \(R_1(k,z)\), the estimate gives the long-time and low-frequency sum rules

\[
\boxed{
\int_{\mathbb R}\frac{1-F_1(k,T)}{k^2}\,dk
\leq CT\sqrt{\log(e+T)},
}
\tag{3}
\]

\[
\boxed{
\int_{\mathbb R}\frac{1-zR_1(k,z)}{k^2}\,dk
\leq Cz^{-1}\sqrt{\log(e+z^{-1})},
\qquad0<z\leq1.
}
\tag{4}
\]

These are actual dynamical bounds for \(G_1\), beyond its short-time tangent estimate. They control a nearly ballistic outer scale and regularize the current source, but remain too weak to determine the KPZ scale \(T^{2/3}\) or its profile.

All norms here are ordinary \(L^2(\gamma)\) norms at a physical cut, or norms of finite physical packets. They are not the translation-summed susceptibility norm of a uniform current. In particular (1) is not by itself a zero-Drude theorem.

## Exact sequential-chain input

At a fixed physical cut, the [sequential-carrier dynamics](sequential-ishimori-flow.md) supplies independent uniform sphere spins \(n_j\), \(j\in\mathbb Z\), at every regularized time. Relabel the auxiliary-index origin so that the chosen centered current is

\[
J_j=-\frac{2n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad J_0=J.
\tag{5}
\]

The regularized generator \(\mathsf A\) satisfies, in every \(L^q\), \(1<q<2\),

\[
\boxed{\mathsf A n_j=\frac12(J_{j-1}-J_j).}
\tag{6}
\]

This is the exact logarithmic spin-chain equation inherited from the commuting noise transformations. The index \(j\) counts transformations and is not the physical spatial coordinate \(u\).

At any fixed time, currents on disjoint bonds are independent. Their vector law is centered and has the exact radial tail

\[
\boxed{\mathbb P(|J_j|>R)=\frac4{4+R^2}.}
\tag{7}
\]

Thus every current lies in \(L^q\), \(q<2\), but not in \(L^2\). The product law persists because the time group preserves Gaussian measure and commutes with the sequential transformation shift.

## A spatial average with controlled fractional moments

For \(1<q<2\), the centered bond average obeys

\[
\boxed{
\left\|\frac1n\sum_{j=1}^nJ_j\right\|_q
\leq C_q\sqrt{\frac{\log(e+n)}n}.
}
\tag{8}
\]

Here is a direct truncation proof. Work first with one component and split at \(b=\sqrt n\):

\[
X_j=J_j^\alpha\mathbf1_{|J_j|\leq b},
\qquad Y_j=J_j^\alpha\mathbf1_{|J_j|>b}.
\]

Both pieces are centered by the exchange symmetry of the two independent spins. The even bonds form an independent family, and so do the odd bonds. Equation (7) gives

\[
\mathbb E X_j^2\leq C\log(e+b),
\qquad
\mathbb E|Y_j|^q\leq C_qb^{q-2}.
\]

The truncated sums have \(L^q\) norm bounded by their \(L^2\) norm, at most \(C\sqrt{n\log(e+n)}\). For the tail sums, the centered independent-sum inequality for \(1<q\leq2\), applied separately to even and odd bonds, gives

\[
\mathbb E\left|\sum Y_j\right|^q
\leq C_qn b^{q-2}=C_qn^{q/2}.
\]

Combining the two parities and the three components proves (8). No assumption on time correlations enters this estimate.

## A bounded-spin coboundary approximation

Define the triangular spin potential

\[
B_n=2\sum_{j=1}^n\left(1-\frac{j-1}n\right)n_j.
\tag{9}
\]

Telescoping (6) gives

\[
\boxed{
\mathsf A B_n=J_0-\frac1n\sum_{j=1}^nJ_j.
}
\tag{10}
\]

The potential is a finite bounded cylinder in the sequential spins and belongs to the \(L^q\) generator domain. Its distribution has a sub-Gaussian bound because its summands are independent centered bounded spins. For every component,

\[
\mathbb P(|B_n^\alpha|>R)
\leq2\exp\left(-\frac{R^2}{Cn}\right).
\tag{11}
\]

The same estimate holds for \(G_1(T)B_n\) by stationarity. Independence between the two times is unnecessary: a union bound gives

\[
\mathbb P(|G_1(T)B_n^\alpha-B_n^\alpha|>R)
\leq4\exp\left(-\frac{R^2}{Cn}\right).
\tag{12}
\]

Integrate (10) in time. The point current integral is already a Bochner integral in \(L^q\), and satisfies

\[
\boxed{
I_T=G_1(T)B_n-B_n+\mathcal E_{T,n},
\qquad
\mathcal E_{T,n}
=\int_0^T G_1(t)\left(\frac1n\sum_{j=1}^nJ_j\right)dt.
}
\tag{13}
\]

The group is an \(L^q\) isometry, so (8) gives

\[
\boxed{
\|\mathcal E_{T,n}\|_q
\leq C_qT\sqrt{\frac{\log(e+n)}n}.
}
\tag{14}
\]

The first term in (13) has Gaussian tails of width \(\sqrt n\); the residual has a fractional-moment bound that improves with \(n\). Choosing \(n\) separately at each tail threshold converts these two facts into a finite second moment for \(I_T\).

## Tail optimization

Fix one \(q\in(1,2)\), for example \(q=3/2\). Equations (12)–(14) imply, with constants independent of \(n,T,R\),

\[
\mathbb P(|I_T^\alpha|>R)
\leq4e^{-R^2/(C n)}
+C_q\left[\frac{T}{R}
\sqrt{\frac{\log(e+n)}n}\right]^q.
\tag{15}
\]

Let \(T\geq2\), set \(L_T=\log(e+T)\), and choose

\[
V_T=C_0T\sqrt{L_T},\qquad x=R^2/V_T\geq1,
\qquad
n(R)=\left\lceil\frac{R^2}{K\log(e+x)}\right\rceil.
\tag{16}
\]

First choose the fixed constant \(K\) large enough that the Gaussian tail below has exponent greater than one, then choose \(C_0\) large enough to absorb the integer rounding for every \(T\geq2\), \(x\geq1\). These choices give

\[
\frac{R^2}{C n(R)}\geq cK\log(e+x),
\]

and

\[
\log(e+n(R))\leq C L_T[1+\log x].
\]

Substituting into (15), and using \(V_T^2=C_0^2T^2L_T\), yields

\[
\boxed{
\mathbb P(|I_T^\alpha|^2>V_Tx)
\leq C(e+x)^{-r}
+C_qx^{-q}[1+\log x]^q,
\qquad x\geq1,
}
\tag{17}
\]

for some \(r>1\). Both terms are integrable in \(x\) because \(q>1\). Integrating the tail below and above \(V_T\) proves

\[
\mathbb E|I_T^\alpha|^2\leq C T\sqrt{\log(e+T)}.
\]

Summing components proves (1). The same argument, replacing \(T\) by \(1+T\) in (16), gives a locally uniform finite \(L^2\) bound for all \(T\geq0\). It is not necessary to optimize that small-time estimate for the low-frequency conclusion.

## Hilbert-space time integral and Laplace source

The integrals obey the additive cocycle identity

\[
I_{T+S}=I_T+G_1(T)I_S
\]

initially in \(L^q\), and hence in \(L^2\) once both sides have the finite second moments proved above. Local boundedness and this identity give an \(L^2\)-continuous version. For example, average \(I_s\) over a fixed interval \([0,h]\); expressing \(I_T\) as the difference of two short endpoint integrals plus \((I-G_1(T))h^{-1}\int_0^hI_sds\) proves continuity at zero from the strong continuity of \(G_1\).

In particular,

\[
\left\|\frac{I_T}{T}\right\|_2
\leq CT^{-1/2}[\log(e+T)]^{1/4}\longrightarrow0.
\tag{18}
\]

This is a point-current time-average estimate. It must not be identified with the translation-summed Drude weight.

For real \(z>0\), integration by parts in \(L^q\) gives

\[
(z-\mathsf A)^{-1}J
=z\int_0^\infty e^{-zT}I_T\,dT.
\tag{19}
\]

The right side is in \(L^2\) by (1), and Minkowski's inequality gives (2). This defines an \(L^2\) frequency-regularized source even though \(J\) itself is not an \(L^2\) vector. The resolvent equation in (19) is interpreted in \(L^q\); it does not assert that this source lies in the \(L^2\) generator domain.

## The physical spin sum rule

The physical coordinate \(u\) is distinct from the sequential index. The regularized flow has the exact continuity equation

\[
G_1(T)\dot W-\dot W=\partial_uI_T
\tag{20}
\]

in spatial distributions. The field \(I_T(u)\) is stationary under physical translations, and (1) makes its value at a cut a genuine \(L^2\) observable.

Use the Fourier convention in which the normalized first-chaos covariance is

\[
\langle W(f),G_1(T)W(g)\rangle
=\frac1{2\pi}\int\overline{\widehat f(k)}
F_1(k,T)\widehat g(k)\,dk.
\]

Reflection and stationarity make \(F_1\) real and even, with \(|F_1|\leq1\) and \(F_1(k,0)=1\). The covariance of the left side of (20) therefore has spectral density \(2(1-F_1(k,T))\).

If \(\nu_T\) is the spatial spectral measure of one component of \(I_T\), equation (20) gives, away from zero,

\[
\nu_T(dk)=\frac{1-F_1(k,T)}{\pi k^2}\,dk.
\]

There is no atom at zero. The underlying physical white-noise shift is ergodic, \(I_T\) is a translation-covariant measurable factor, and its mean is zero. Thus the only invariant spatial component vanishes. Consequently one has the exact identity

\[
\boxed{
\|I_T^\alpha(0)\|_2^2
=\frac1\pi\int_{\mathbb R}
\frac{1-F_1(k,T)}{k^2}\,dk.
}
\tag{21}
\]

This proves (3). The integrand is nonnegative, so Laplace integration and Tonelli give

\[
\int\frac{1-zR_1(k,z)}{k^2}dk
=\pi z\int_0^\infty e^{-zT}
\|I_T^\alpha(0)\|_2^2dT,
\qquad
R_1(k,z)=\int_0^\infty e^{-zT}F_1(k,T)dT.
\tag{22}
\]

Equation (1) proves (4). This is a controlled low-frequency bound on the actual regularized spin resolvent, rather than a formula involving an unconstructed memory kernel.

## Packet consequence and limitation

For a real smooth packet \(f\), continuity and (1) imply

\[
\|G_1(T)W(f)-W(f)\|_2^2
\leq C\|f'\|_1^2T\sqrt{\log(e+T)}.
\tag{23}
\]

For the normalized packet \(f_L(u)=L^{-1/2}f(u/L)\), this becomes

\[
\boxed{
\|G_1(T)W(f_L)-W(f_L)\|_2^2
\leq C_f\frac{T\sqrt{\log(e+T)}}L.
}
\tag{24}
\]

Hence the spin packet is frozen on scales with
\(T\sqrt{\log(e+T)}/L\to0\). Equivalently, a nontrivial spreading profile cannot have a scale growing faster than this nearly ballistic bound, whenever its Fourier deficit remains nonzero on a fixed rescaled interval.

The resolvent version also follows directly from (2):

\[
\|W(f)-z(z-\mathsf A)^{-1}W(f)\|_2
\leq C\|f'\|_1z^{-1/2}
[\log(e+z^{-1})]^{1/4}.
\]

By the spectral theorem, its square equals
\(\|W(f)\|_2^2-z\operatorname{Re}\langle W(f),(z-\mathsf A)^{-1}W(f)\rangle\).
This yields a normalized packet deficit of order
\(\sqrt{\log(e+z^{-1})}/(Lz)\).

The KPZ window is \(L\asymp T^{2/3}\), or \(L\asymp z^{-2/3}\). Bounds (4) and (24) do not control that window: they neither establish a nontrivial scale there nor distinguish the Prähofer–Spohn profile from another shape. Additional spatial covariance or memory cancellation for the integrated current is needed. The present result supplies a finite Hilbert-space current source and a rigorous long-time outer-scale estimate with which to formulate that sharper problem.
