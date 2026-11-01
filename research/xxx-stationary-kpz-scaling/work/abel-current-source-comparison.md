# A strong quantum–classical comparison for Abel current sources

Date: 2026-11-01. Status: analytic common-Hilbert source comparison and a compatible slow Abel diagonal, not independently reviewed. No numerical computation was performed.

At every fixed Abel frequency, the actual time-regularized quantum bond current converges strongly to the selected classical bond current under the product spin-harmonic Hilbert-space identification. Exact continuity then makes the comparison uniform over every packet width. A sufficiently slowly decreasing Abel frequency can be chosen on the polynomial large-prefix regime, including $N=a^{27}$.

The comparison reaches the regularized packet generator and its positive energy form. The same source replacement preserves the critical spin-resolvent response with an explicit vanishing error. Propagation of the retained source at frequency $N^{-3/2}$ remains unproved; fixed-frequency current convergence is not promoted to that long-time theorem.

## Generator and current convention

Let $\mathcal A_a$ be the accelerated quantum cut-chain generator and $\mathcal A_\infty$ the selected unit-label Ishimori generator. Their continuity equations are

\[
\mathcal A_an_j^z=T_{a,j}^z-T_{a,j-1}^z,
\qquad
\mathcal A_\infty n_j^z=g_j^z-g_{j-1}^z,
\]

\[
T_{a,j}^z=-i[2H_{J_{j,j+1}},S_j^z],\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

Write $V_a(t)=e^{t\mathcal A_a}$ and $G(t)=e^{t\mathcal A_\infty}$ for the actual stationary time groups. The tracial or classical point-current integrals are

\[
I_{a,j}(t)=\int_0^tV_a(u)T_{a,j}^z\,du,
\qquad
I_{\infty,j}(t)=\int_0^tG(u)g_j^z\,du.
\tag{2}
\]

The classical integral is initially defined in $L^p$, $1<p<2$, and is in $L^2$ by the established time-integrated-current theorem. The quantum integral is in $L^2$ at every finite $a$. Use the inputs from [the uniform quantum current note](uniform-quantum-current.md), including its classical counterpart:

\[
\boxed{
\sup_{a\in\{1,3/2,\ldots\}\cup\{\infty\}}
\|I_{a,0}(t)\|_2^2
\leq C(1+t)\sqrt{\log(e+t)},\qquad t\geq0,
}
\tag{3}
\]

\[
\boxed{
\|I_{a,0}(t)\|_2^2
\longrightarrow\|I_{\infty,0}(t)\|_2^2
\quad\text{at every fixed }t.
}
\tag{4}
\]

Equation (4) is that note's actual second-moment convergence, obtained using uniform integrability after time integration. It is not an instantaneous-current second-moment claim.

## Common product-harmonic Hilbert space

Let

\[
\mathscr H_\infty=L^2\!\left((S^2)^{\mathbb Z},
\bigotimes_{j\in\mathbb Z}d\omega(n_j)\right).
\]

On each quantum spin-$s$ factor, identify its orthonormal irreducible tensor operators of ranks $0,\ldots,2a-1$ with the corresponding normalized spherical harmonics, using the positive rank-one phase. Tensor products over finite sets of sites and Hilbert completion give an isometry

\[
\boxed{\mathscr I_a:L^2(\tau_a)\longrightarrow\mathscr H_\infty.}
\tag{5}
\]

It intertwines spatial shifts exactly. Its image consists of product harmonics whose local ranks are at most $2a-1$. It is a Hilbert-space identification, not a multiplicative embedding of the quantum observable algebra into classical random variables.

Put

\[
\varkappa_a=\tau_a((S_j^z/a)^2)=\frac{a^2-1/4}{3a^2},
\qquad
Z_{a,N}(f)=\frac1{\sqrt{\varkappa_aN}}
\sum_jf(j/N)\frac{S_j^z}{a},
\]

\[
Z_{\infty,N}(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z.
\tag{6}
\]

The rank-one normalization gives the exact equality

\[
\boxed{\mathscr I_aZ_{a,N}(f)=Z_{\infty,N}(f)}
\tag{7}
\]

for every $a,N$ and every square-summable sampled profile. Thus there is no initial normalized-spin source error in this common Hilbert space.

## Weak-to-strong comparison of the actual integrated current

The second-moment convergence (4) is not sufficient alone for strong convergence under (5). The required mixed-test convergence follows from the existing bounded semiclassical theorem and the tangent regularization, as follows.

Let $p$ be a fixed finite product of spherical harmonics, and let $\mathscr Q_ap=\mathscr I_a^*p$ once $a$ is large enough to retain its local ranks. There is a fixed normalized-spin polynomial lift $P_a$ of $p$, with uniformly bounded operator norm and

\[
\boxed{\|\mathscr Q_ap-P_a\|_2\leq C_p/a.}
\tag{8}
\]

For clarity, one may take a symmetric traceless polynomial for each local harmonic and multiply the different site factors. The rank-raising coefficient of $K/(2a)$ differs from the sphere-coordinate coefficient by $\sqrt{1-\ell^2/(4a^2)}$ at the fixed edge $\ell$; this is [the exact spin-harmonic formula](spatial-channel-comparison.md#spin-harmonic-identification). A fixed product of such edge coefficients differs by $O_p(a^{-2})$. If an ordered normalized-spin polynomial is used, reordering costs only $O_p(a^{-1})$, since $[S^\alpha/a,S^\beta/a]=ia^{-1}\epsilon_{\alpha\beta\gamma}S^\gamma/a$. These observations give the stated conservative bound and the uniform operator norm.

Let $T_{a,j,\epsilon}$ and $g_{j,\epsilon}$ be the bounded two-spin tangent regularizations. For any fixed $1<p_0<2$, the cutoff bound in [the quantum current note, equation (20)](uniform-quantum-current.md#semiclassical-convergence-of-integrated-current-second-moments) gives

\[
\left\|I_{a,0}(t)-
\int_0^tV_a(u)T_{a,0,\epsilon}\,du\right\|_{p_0}
\leq C_{p_0}t\epsilon^{(2-p_0)/(2p_0)},
\tag{9}
\]

uniformly in $a$, with the same classical estimate. At fixed $\epsilon$, both the initial polynomial $P_a$ and the regularized current have bounded fixed-cut realizations. The [bounded multitime semiclassical theorem](stationary-quantum-tangent.md#fixed-positive-label-dynamical-matching), applied through the exact cut-chain recoding, therefore gives

\[
\tau_a\!\left[P_a^*
\int_0^tV_a(u)T_{a,0,\epsilon}\,du\right]
\longrightarrow
\mathbb E\!\left[\overline p
\int_0^tG(u)g_{0,\epsilon}\,du\right].
\]

The bounded regularization permits ordinary dominated integration on the fixed time interval. Remove $\epsilon$ using (9), Hölder, and the uniform operator bound on $P_a$. Finally replace $P_a$ by $\mathscr Q_ap$ using (8) and the fixed-$t$ bound (3). This proves explicitly

\[
\boxed{
\langle p,\mathscr I_a I_{a,0}(t)\rangle
=\tau_a[(\mathscr Q_ap)^*I_{a,0}(t)]
\longrightarrow
\mathbb E[\overline p I_{\infty,0}(t)].
}
\tag{10}
\]

Finite product harmonics are dense in $\mathscr H_\infty$. Equation (3) extends (10) to weak convergence against every fixed Hilbert vector. Equation (4) identifies the limiting norm. Weak convergence plus convergence of norms in one Hilbert space consequently yields

\[
\boxed{
\mathscr I_a I_{a,0}(t)\longrightarrow I_{\infty,0}(t)
\quad\text{strongly in }\mathscr H_\infty,
\quad t\text{ fixed}.
}
\tag{11}
\]

This proof uses both mixed tests and actual second moments. Spectral-law convergence of the isolated current integral would not establish (11).

## Strong Abel-current comparison

For $0<\eta\leq1$, define the susceptibility-normalized Abel current through its convergent $L^2$ integral:

\[
\boxed{
C_{a,\eta}
=\frac{\eta^2}{\sqrt{\varkappa_a}}
\int_0^\infty e^{-\eta t}I_{a,0}(t)\,dt,
\qquad
C_{\infty,\eta}
=\sqrt3\eta^2\int_0^\infty e^{-\eta t}I_{\infty,0}(t)\,dt.
}
\tag{12}
\]

At finite $a$, this is $\eta(\eta-\mathcal A_a)^{-1}T_{a,0}^z/\sqrt{\varkappa_a}$. The same expression holds in classical $L^{p_0}$; (12) supplies its $L^2$ realization even though $g_0^z\notin L^2$.

The Laplace tails in (12) are uniform in $a$ by (3). On a finite time interval, (11), the same bound, and dominated Bochner integration give convergence. Therefore

\[
\boxed{
\epsilon_a(\eta):=
\|\mathscr I_aC_{a,\eta}-C_{\infty,\eta}\|_2
\longrightarrow0
\qquad(\eta>0\text{ fixed}).
}
\tag{13}
\]

The same integral estimate gives an explicit common norm bound. Set

\[
M(\eta)^2=\eta\sqrt{\log(e+\eta^{-1})}.
\]

Changing variables $u=\eta t$ in (12) and using (3) proves

\[
\boxed{
\sup_{a\in\{1,3/2,\ldots\}\cup\{\infty\}}
\|C_{a,\eta}\|_2\leq C M(\eta).
}
\tag{14}
\]

The constants are independent of packet width because no packet has yet been inserted.

## Width-uniform regularized-generator comparison

Let

\[
Q_{\eta,a}=\eta(\eta-\mathcal A_a)^{-1},\qquad
Q_{\eta,\infty}=\eta(\eta-\mathcal A_\infty)^{-1}.
\]

Exact continuity gives

\[
\boxed{
\mathcal A_aQ_{\eta,a}Z_{a,N}(f)
=\frac1{\sqrt N}\sum_j
[f(j/N)-f((j+1)/N)]\,\tau_jC_{a,\eta},
}
\tag{15}
\]

with the identical classical formula. On the classical side one first obtains this identity in $L^{p_0}$; both sides then belong to $L^2$ by (12), and $Q_{\eta,\infty}Z$ is in the domain of the closed $L^2$ generator. It does not require the unregularized classical packet to be in that domain.

The isometry $\mathscr I_a$ intertwines every $\tau_j$, and

\[
\sum_j|f(j/N)-f((j+1)/N)|\leq\|f'\|_1.
\]

Subtracting (15) in the common Hilbert space therefore proves the actual source estimate

\[
\boxed{
\sup_{N\geq1}\sqrt N
\left\|\mathscr I_a\mathcal A_aQ_{\eta,a}Z_{a,N}(f)
-\mathcal A_\infty Q_{\eta,\infty}Z_{\infty,N}(f)\right\|_2
\leq\|f'\|_1\epsilon_a(\eta).
}
\tag{16}
\]

This comparison is uniform over arbitrary growing packet widths. It follows from strong comparison of the time-integrated bond source, not from treating time-integrated currents at separated bonds as independent.

Combining (14)–(16) and Cauchy–Schwarz gives, for every fixed pair of Schwartz profiles $f,g$,

\[
\boxed{
\begin{aligned}
\sup_{N\geq1}N\big|&
\langle\mathcal A_aQ_{\eta,a}Z_{a,N}(f),
\mathcal A_aQ_{\eta,a}Z_{a,N}(g)\rangle\\
&-\langle\mathcal A_\infty Q_{\eta,\infty}Z_{\infty,N}(f),
\mathcal A_\infty Q_{\eta,\infty}Z_{\infty,N}(g)\rangle
\big|
\leq C_{f,g}M(\eta)\epsilon_a(\eta).
\end{aligned}
}
\tag{17}
\]

In particular (17) compares the two positive regularized-generator energies when $f=g$.

The regularized spin sources themselves also align. The exact resolvent identity is $Q_\eta=I+\eta^{-1}\mathcal A Q_\eta$. Using (7) to cancel their initial packets gives

\[
\boxed{
\sup_{N\geq1}\sqrt N
\|\mathscr I_aQ_{\eta,a}Z_{a,N}(f)
-Q_{\eta,\infty}Z_{\infty,N}(f)\|_2
\leq\frac{\|f'\|_1}{\eta}\epsilon_a(\eta).
}
\tag{18}
\]

## A slow Abel diagonal compatible with the large-prefix theorem

There exists a decreasing choice $\eta(a)\to0$, defined for every sufficiently large allowed auxiliary size, such that

\[
\boxed{
\eta(a)\geq a^{-1},\qquad
\epsilon_a(\eta(a))=o(M(\eta(a))).
}
\tag{19}
\]

This is a quantified selection requirement on the proved fixed-frequency convergence, not an asserted power-law rate. To construct it, take $\eta_j=1/j$, choose increasing thresholds $A_j\geq j$ so large that $\epsilon_a(\eta_j)\leq M(\eta_j)/j$ for every $a\geq A_j$, and put $\eta(a)=\eta_j$ on $[A_j,A_{j+1})$. Equation (13) supplies each threshold, and $A_j\geq j$ gives the lower bound in (19). The rate at which these thresholds grow has not been estimated.

On this one choice, for any packet widths $N=N(a)$,

\[
\boxed{
\frac{\sqrt N}{M(\eta)}
\|\mathscr I_a\mathcal A_aQ_{\eta,a}Z_{a,N}(f)
-\mathcal A_\infty Q_{\eta,\infty}Z_{\infty,N}(f)\|_2
\longrightarrow0,
}
\tag{20}
\]

\[
\boxed{
\frac{N}{\eta\sqrt{\log(e+\eta^{-1})}}
\left|
\|\mathcal A_aQ_{\eta,a}Z_{a,N}(f)\|_2^2
-\|\mathcal A_\infty Q_{\eta,\infty}Z_{\infty,N}(f)\|_2^2
\right|\longrightarrow0.
}
\tag{21}
\]

The same comparison on the uniform energy scale holds for the mixed form (17). The normalization is the proved common upper envelope, not either model's actual energy. No positive lower bound, nonzero limiting normalized energy, or ratio of the two energies tending to one is claimed.

The construction is compatible with $N/a^{26}\to\infty$, for example $N=\lceil a^{27}\rceil$. Equation (18) then gives a vanishing common-Hilbert source error. Its bound is

\[
o\!\left(
\frac{[\log(e+\eta^{-1})]^{1/4}}{\sqrt{N\eta}}
\right),
\tag{22}
\]

and $\eta\geq a^{-1}$ makes it at most $o(a^{-13}[\log(e+a)]^{1/4})$ for that example. The Abel averaging time is at most $a$, while the desired cut-chain observation time is of order $N^{3/2}$. No comparison over that latter time interval has been used to prove (20)–(22).

## Preservation of the target positive response

For either actual generator let $\mathsf S_z$ and $\mathsf D_z$ be the positive spin-resolvent and generator-response forms in [the Abel packet regularization](abel-packet-regularization.md#positive-response-error-at-any-target-frequency). With $z=z_0N^{-3/2}$ and the diagonal (19), its exact same-generator bounds at one Abel step give

\[
\boxed{
0\leq\mathsf S_z(Z)-\mathsf S_z(Q_\eta Z)
\leq C_{f,z_0}\frac{a^2}{N^3},
}
\tag{23}
\]

\[
\boxed{
0\leq\mathsf D_z(Z)-\mathsf D_z(Q_\eta Z)
\leq C_f\frac{a\sqrt{\log(e+a)}}{N}.
}
\tag{24}
\]

Equation (23) uses $(z/(z+\eta))^2\leq z^2a^2$; (24) uses the actual integrated-current bound and $\eta^{-1}\leq a$. Both vanish throughout the polynomial large-prefix regime. They apply separately to the quantum and selected classical groups, with uniform constants.

Consequently the sources compared in (18) and their regularized generators compared in (20) preserve the original critical positive response to the stated errors. What is not proved is equality of that response after the retained sources propagate under their respective generators. The large norm of a resolvent at frequency $N^{-3/2}$ cannot be replaced by the fixed-frequency comparison (13), and the threshold construction (19) supplies no prescribed rate at the target frequency. The result establishes an actual compatible quantum–classical temporal source comparison, while leaving that remaining dynamical propagation estimate explicit.
