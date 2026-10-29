# Projected current memory and the KPZ profile

The exact density resolvent reduces the conjecture to a joint small-momentum, small-frequency limit of a projected current correlation. This supplies a sufficient analytic target, but no estimate proving that limit is available here. A momentum-independent power-law memory produces the correct exponent and a different profile, so determining a current exponent cannot close this route.

Status: analytic derivation, 2026-10-29; not independently reviewed. The microscopic convention is exactly that of [the input](../input/98-xxx-stationary-kpz-scaling.md). The uniform Fourier bound and frequency spectral measure used below are derived in [exact structure](exact-structure.md).

## Exact finite-volume reduction

On a periodic chain of length \(L\geq 5\), use the normalized Hilbert–Schmidt inner product \((A,B)=2^{-L}\operatorname{Tr}(A^\dagger B)\) and the self-adjoint Liouvillian \(\mathcal L A=[H_L,A]\). At an allowed momentum \(k=2\pi n/L\), set

\[
A_k=\frac{2}{\sqrt L}\sum_xe^{-ikx}S_x^z,
\qquad
J_k=\frac{2}{\sqrt L}\sum_xe^{-ikx}j_x,
\qquad
j_x=S_x^xS_{x+1}^y-S_x^yS_{x+1}^x.
\]

Product-trace orthogonality gives

\[
(A_k,A_k)=1,\qquad (A_k,J_k)=0,\qquad (J_k,J_k)=\frac12.
\]

The continuity equation is

\[
i\mathcal L S_x^z=j_{x-1}-j_x,
\qquad
\mathcal L A_k=i(1-e^{-ik})J_k.
\]

Let \(P_k=|A_k)(A_k|\), \(Q_k=1-P_k\). In particular \(P_k\mathcal L P_k=0\). For real \(z>0\), define

\[
R_L(k,z)=(A_k,(z-i\mathcal L)^{-1}A_k)
=\int_0^\infty e^{-zt}F_L(k,t)\,dt,
\]

where \(F_L(k,t)=(A_k,e^{it\mathcal L}A_k)\). Reflection makes this the Fourier transform \(4\sum_xC_L(x,t)e^{-ikx}\), with no sign-convention ambiguity. The Schur complement of \(z-i\mathcal L\) yields the exact identity

\[
\boxed{
R_L(k,z)=\frac{1}{z+\lambda(k)\mathcal K_L(k,z)},
\qquad \lambda(k)=4\sin^2(k/2),
}
\]

\[
\mathcal K_L(k,z)=
(J_k,Q_k(z-iQ_k\mathcal L Q_k)^{-1}Q_kJ_k).
\]

The plus sign in the denominator comes from the two off-diagonal factors \(-i\mathcal L\). The memory uses projected evolution. Replacing it by an unprojected current correlation at nonzero momentum is an additional approximation.

## Thermodynamic limit

Let \(F(k,t)=4\sum_x C(x,t)e^{-ikx}\). Locality gives continuity in \(k\) at every finite \(t\), and the unitary compression bound gives \(|F(k,t)|\leq1\). Taking \(L\to\infty\), with allowed \(k_L\to k\), therefore gives

\[
R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt.
\]

The symmetric probability measure \(\nu_k\) representing the time correlation gives

\[
R(k,z)=\int_{\mathbb R}\frac{z}{z^2+\omega^2}\,d\nu_k(\omega)>0.
\]

For \(k\notin2\pi\mathbb Z\), one can define the thermodynamic memory without making any assertion about unbounded projected infinite-volume operators:

\[
\mathcal K(k,z)=\frac{R(k,z)^{-1}-z}{\lambda(k)}.
\]

This is the limit of the finite-volume scalar memories above. Since \(R(k,z)\leq 1/z\), it is nonnegative for real \(z>0\). At \(k=0\), \(F(0,t)=1\) and the density resolvent alone cannot recover the current memory; dividing by \(\lambda(0)\) is not allowed.

## A sufficient resolvent limit

Write \(f=f_{\mathrm{KPZ}}\), using the exact variance-one normalization in the input, and use \(\widehat f(p)=\int e^{-ipu}f(u)\,du\). For some fixed \(a>0\), define

\[
\Phi_a(p,\tau)=\widehat f(ap|\tau|^{2/3}),
\qquad
R_a(p,z)=\int_0^\infty e^{-z\tau}\Phi_a(p,\tau)\,d\tau.
\]

A sufficient condition for the conjecture is, for almost every fixed \(p\ne0\) and every \(z>0\),

\[
\boxed{
\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z)
\longrightarrow R_a(p,z)
\quad(\varepsilon\downarrow0).
}
\]

The quantifiers can be read on one common full-measure set of \(p\); convergence first on a countable dense set of \(z>0\), followed by the resolvent bounds, also suffices. This is a sufficient condition stronger than the input's spatial distributional statement; no converse pointwise-in-\(p\) assertion is made. An [averaged resolvent criterion](resolvent-criterion.md) gives an equivalence at exactly the requested topology.

Here is the reason that Laplace convergence is enough in this setting. The left side is the Stieltjes-type transform of the symmetric probability measure obtained from \(\nu_{\varepsilon p}\) by scaling frequency by \(\varepsilon^{-3/2}\). Every subsequence has a vaguely convergent subsubsequence. The kernels \(z/(z^2+\omega^2)\) vanish at infinity and determine a symmetric measure uniquely, so its transform is \(R_a(p,z)\). Moreover,

\[
\lim_{z\to\infty}zR_a(p,z)=\Phi_a(p,0)=1.
\]

Monotone convergence applied to \(z^2/(z^2+\omega^2)\) shows that the limiting measure has mass one. Thus there is no escaped frequency mass and convergence is weak convergence of probability measures. Their characteristic functions converge pointwise. Uniqueness of the Laplace transform, and continuity of \(\Phi_a(p,\tau)\), identify the limit as \(\Phi_a(p,\tau)\). Consequently

\[
F(\varepsilon p,\varepsilon^{-3/2}\tau)
\longrightarrow \widehat f(ap|\tau|^{2/3}).
\]

At \(\tau=1\), Fourier inversion against a Schwartz test and \(|F|\leq1\) prove the required spatial limit, with \(t=\varepsilon^{-3/2}\). This argument avoids an unjustified general claim that Laplace convergence alone implies pointwise time convergence: positivity of the frequency measure is essential.

Equivalently, where the target resolvent is positive, the sufficient memory target is

\[
\boxed{
\varepsilon^{1/2}\mathcal K(\varepsilon p,\varepsilon^{3/2}z)
\longrightarrow
\mathcal K_a(p,z)
:=\frac{R_a(p,z)^{-1}-z}{p^2}.
}
\]

The stationary KPZ two-point function has a nonnegative temporal spectral measure, so \(R_a(p,z)>0\); see the frequency-space covariance in [Prähofer–Spohn, Section 5.3](https://arxiv.org/pdf/cond-mat/0212519v2). The target is a function of the joint scaling variable \(p z^{-2/3}\), not a single transport coefficient.

## Why a scalar power law does not determine the profile

Consider the additional, unproved closure

\[
\mathcal K_a(p,z)=D z^{-1/3},\qquad D>0,
\]

independent of \(p\). It predicts

\[
R_{\mathrm{frac}}(p,z)=\frac{1}{z+Dp^2z^{-1/3}}
=\frac{z^{1/3}}{z^{4/3}+Dp^2},
\]

\[
\Phi_{\mathrm{frac}}(p,\tau)=E_{4/3}(-Dp^2\tau^{4/3}),
\qquad E_\alpha(w)=\sum_{n=0}^\infty\frac{w^n}{\Gamma(1+\alpha n)}.
\]

This is a fractional diffusion-wave profile with spreading exponent \(2/3\). Fourier inversion at the Laplace-transform level gives directly

\[
\widetilde g_{\mathrm{frac}}(x,z)
=\frac{1}{2\sqrt D}z^{-1/3}
\exp\!\left(-\frac{|x|}{\sqrt D}z^{2/3}\right).
\]

Its time-domain density is

\[
g_{\mathrm{frac}}(x,\tau)
=\frac{1}{2\sqrt D\,\tau^{2/3}}
M_{2/3}\!\left(\frac{|x|}{\sqrt D\,\tau^{2/3}}\right),
\qquad
M_\nu(r)=\sum_{n=0}^\infty\frac{(-r)^n}{n!\,\Gamma(1-\nu(n+1))}.
\]

The transform pair and convergent Wright-function series appear in [Mainardi, Luchko and Pagnini, equations (4.22)–(4.24)](https://arxiv.org/pdf/cond-mat/0702419). Applying the series at the origin gives

\[
M_{2/3}'(0)=-\frac{1}{\Gamma(-1/3)}>0.
\]

Thus its even spatial extension has a nonzero cusp slope and a local minimum at the origin. No dilation turns it into the smooth even Prähofer–Spohn profile specified by [the Painlevé representation, equations (3.27)–(3.42)](https://arxiv.org/pdf/cond-mat/0212519v2). The closure has mass one and finite spatial moments, so its failure is a shape failure, not a normalization problem.

This excludes the proposed scalar closure as a proof of the target. It is not a counterexample for XXX, because the closure has not been derived from XXX.

## A quantitative target for further analysis

Put

\[
H(q)=\int_0^\infty e^{-s}\widehat f(qs^{2/3})\,ds.
\]

Then

\[
R_a(p,z)=z^{-1}H(apz^{-2/3}),
\qquad
\mathcal K_a(p,z)=\frac{z}{p^2}
\left[H(apz^{-2/3})^{-1}-1\right].
\]

Since \(\int u^2f(u)\,du=1\), its small-\(p\) limit at fixed \(z>0\) is

\[
\lim_{p\to0}\mathcal K_a(p,z)
=\frac{a^2\Gamma(7/3)}2\,z^{-1/3}.
\]

This explains exactly where the scalar power law belongs: it is only the leading small-\(p z^{-2/3}\) expansion of the desired joint limit. If \(m_4=\int u^4 f(u)\,du\), the next term is

\[
\mathcal K_a(p,z)
=b z^{-1/3}+(b^2-c)p^2z^{-5/3}+o(p^2),
\qquad
b=\frac{a^2\Gamma(7/3)}2,
\quad c=\frac{a^4m_4\Gamma(11/3)}{24}.
\]

Recovering these coefficients from microscopic current correlations, with control uniform in the simultaneous limit, would distinguish profile information from the exponent. The present derivation does not justify exchanging \(p\to0\) with the microscopic scaling limit, nor inferring microscopic moment convergence from the input's weak topology.

The next analytic problem is to retain the momentum dependence of the projected current memory in the giant-string regime. Neither a zero-momentum Green–Kubo asymptotic nor an unproved fractional closure supplies this information.
