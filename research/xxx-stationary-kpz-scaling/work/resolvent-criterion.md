# Equivalent averaged resolvent criterion

Date: 2026-10-29. Status: analytic derivation, not independently reviewed. This note proves an exact reformulation of the weak scaling conjecture in [the input](../input/98-xxx-stationary-kpz-scaling.md). It removes the extra pointwise-in-momentum requirement from the sufficient condition in [the memory route](memory-route.md). It does not establish the required microscopic resolvent asymptotic.

## Setting

All microscopic quantities below are defined after the thermodynamic limit. Let

\[
F(k,t)=4\sum_{x\in\mathbb Z}C(x,t)e^{-ikx},\qquad
R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt\quad(z>0).
\]

The exact results in [the correlation note](exact-structure.md) give

\[
|F(k,t)|\leq1,\qquad
F(k,t)=\int_{\mathbb R}\cos(\omega t)\,\nu_k(d\omega),
\]

where \(\nu_k\) is a symmetric probability measure. In particular,

\[
R(k,z)=\int_{\mathbb R}\frac{z}{z^2+\omega^2}\,\nu_k(d\omega),
\qquad 0<R(k,z)\leq z^{-1}.
\]

Fix \(a>0\), put \(f=f_{\mathrm{KPZ}}\), and use the Fourier convention \(\widehat f(q)=\int e^{-iqu}f(u)\,du\). Define

\[
\Phi_a(p,\tau)=\widehat f(ap|\tau|^{2/3}),\qquad
R_a(p,z)=\int_0^\infty e^{-z\tau}\Phi_a(p,\tau)\,d\tau,
\]

\[
F_\varepsilon(p,\tau)=F(\varepsilon p,\varepsilon^{-3/2}\tau),\qquad
\mathscr R_\varepsilon(p,z)
=\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z).
\]

A change of time variable gives the exact identity

\[
\mathscr R_\varepsilon(p,z)
=\int_0^\infty e^{-z\tau}F_\varepsilon(p,\tau)\,d\tau.
\]

Because \(f\) is a probability density, \(\Phi_a\) is bounded by one, continuous in \((p,\tau)\), and \(\Phi_a(p,0)=1\). The proof below does not require a separate assumption that \(\tau\mapsto\Phi_a(p,\tau)\) is positive definite. Such positivity is a necessary consequence if the equivalent criteria hold.

## Equivalence theorem

For this fixed \(a\), the following assertions are equivalent.

1. The exact Schwartz-test limit in the input holds:

    \[
    4\sum_x C(x,t)\varphi\!\left(\frac{x}{at^{2/3}}\right)
    \longrightarrow \int f(u)\varphi(u)\,du
    \qquad(\varphi\in\mathcal S(\mathbb R)).
    \]

2. For every complex \(\psi\in\mathcal S(\mathbb R)\) and every real \(z>0\),

    \[
    \boxed{
    \int_{\mathbb R}\psi(p)\,
    \varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z)\,dp
    \longrightarrow
    \int_{\mathbb R}\psi(p)R_a(p,z)\,dp.
    }
    \]

3. For every complex \(\psi\in L^1(\mathbb R)\) and every finite \(T>0\),

    \[
    \sup_{|\tau|\leq T}
    \left|
    \int_{\mathbb R}\psi(p)
    \big[F_\varepsilon(p,\tau)-\Phi_a(p,\tau)\big]\,dp
    \right|\longrightarrow0.
    \]

In assertion 2 it is sufficient to test nonnegative \(\psi\in C_c^\infty(\mathbb R)\). It is also sufficient to use \(z\) in any fixed countable dense subset of \((0,\infty)\). Thus the criterion keeps the original spatially weak topology and does not require pointwise convergence at individual momenta.

## From the input to the resolvent

The Fourier criterion in the correlation note rewrites assertion 1 as

\[
F\!\left(\frac{q}{at^{2/3}},t\right)
\overset{*}{\rightharpoonup}\widehat f(q)
\quad\text{in }L^\infty(\mathbb R_q).
\]

For each fixed \(\tau>0\), set \(t=\varepsilon^{-3/2}\tau\) and change variables \(q=a\tau^{2/3}p\). This gives

\[
\int\psi(p)F_\varepsilon(p,\tau)\,dp
\longrightarrow
\int\psi(p)\Phi_a(p,\tau)\,dp.
\]

At \(\tau=0\) the equality already holds, since both multipliers are one. The integrated expressions have absolute value at most \(\|\psi\|_1\). Dominated convergence in \(\tau\), with weight \(e^{-z\tau}\), now proves assertion 2. This implication uses no exchange of the thermodynamic and hydrodynamic limits.

## From the resolvent to time convergence

Choose a nonnegative \(\psi\in C_c^\infty(\mathbb R)\) with \(M_\psi=\int\psi>0\), and write

\[
h_{\varepsilon,\psi}(\tau)
=M_\psi^{-1}\int\psi(p)F_\varepsilon(p,\tau)\,dp,
\qquad
h_{a,\psi}(\tau)
=M_\psi^{-1}\int\psi(p)\Phi_a(p,\tau)\,dp.
\]

The first function is continuous, even, positive definite, and equals one at zero. Bochner's theorem therefore supplies a symmetric probability measure \(P_{\varepsilon,\psi}\) with characteristic function \(h_{\varepsilon,\psi}\). Equivalently it is the \(\psi/M_\psi\)-weighted mixture of the laws of \(\omega/\varepsilon^{3/2}\) under \(\nu_{\varepsilon p}\). Define

\[
r_{\varepsilon,\psi}(z)
=M_\psi^{-1}\int\psi(p)\mathscr R_\varepsilon(p,z)\,dp
=\int\frac{z}{z^2+\Omega^2}\,P_{\varepsilon,\psi}(d\Omega),
\]

\[
r_{a,\psi}(z)=M_\psi^{-1}\int\psi(p)R_a(p,z)\,dp.
\]

Assertion 2 gives \(r_{\varepsilon,\psi}(z)\to r_{a,\psi}(z)\) for every \(z>0\). Continuity and normalization of the proposed time function give

\[
\lim_{z\to\infty}z r_{a,\psi}(z)
=\lim_{z\to\infty}\int_0^\infty e^{-s}h_{a,\psi}(s/z)\,ds
=1.
\]

This prevents frequency mass from escaping. Explicitly, for \(B,z>0\),

\[
\begin{aligned}
P_{\varepsilon,\psi}(|\Omega|>B)
&\leq\left(1+\frac{z^2}{B^2}\right)
\int\frac{\Omega^2}{z^2+\Omega^2}\,P_{\varepsilon,\psi}(d\Omega)\\
&=\left(1+\frac{z^2}{B^2}\right)
\big[1-zr_{\varepsilon,\psi}(z)\big].
\end{aligned}
\]

First choose large \(z\) so that \(1-zr_{a,\psi}(z)\) is small, then set \(B\geq z\) and take small \(\varepsilon\). This proves asymptotic tightness of the probability measures. Every sequence \(\varepsilon_n\downarrow0\) therefore has a subsequence converging weakly to a symmetric probability measure \(P_\psi\).

Its transform is \(r_{a,\psi}(z)\), because \(z/(z^2+\Omega^2)\) is bounded and continuous. These transforms determine a symmetric finite measure uniquely: they are Laplace transforms of its cosine characteristic function, so uniqueness follows from uniqueness of the Laplace transform and then of the Fourier transform. Hence every subsequential limit is the same, and the full family \(P_{\varepsilon,\psi}\) converges weakly to \(P_\psi\).

Characteristic functions consequently converge, uniformly on compact time intervals, to

\[
h_\psi(\tau)=\int\cos(\Omega\tau)\,P_\psi(d\Omega).
\]

The Laplace transform of \(h_\psi\) is \(r_{a,\psi}\), which is also the Laplace transform of the bounded continuous function \(h_{a,\psi}\). Laplace-transform uniqueness therefore gives

\[
h_\psi(\tau)=h_{a,\psi}(\tau)\qquad(\tau\geq0),
\]

and evenness extends the equality to negative time. This proves assertion 3 for nonnegative smooth compactly supported \(\psi\).

For completeness, convergence of characteristic functions is uniform on compact time intervals because tightness makes their high-frequency contribution uniformly small, while on a fixed bounded frequency interval \(\cos(\Omega\tau)\) is uniformly equicontinuous in \(\tau\). A finite time mesh then upgrades pointwise convergence to uniform convergence. No differentiability or finite second frequency moment is needed.

Every real \(\psi\in C_c^\infty\) is a difference of two nonnegative smooth compactly supported functions: choose a nonnegative smooth cutoff \(\eta\) equal to one on its support and write \(\psi=(B\eta+\psi)-B\eta\), with \(B\geq\|\psi\|_\infty\). Treat real and imaginary parts separately. Finally \(C_c^\infty\) is dense in \(L^1\), and \(|F_\varepsilon|,|\Phi_a|\leq1\) makes this extension uniform in both \(\varepsilon\) and \(\tau\). Assertion 3 follows for all complex \(L^1\) weights.

## Closing the equivalence

Assertion 3 at \(\tau=1\) yields

\[
F(\varepsilon p,\varepsilon^{-3/2})
\overset{*}{\rightharpoonup}\widehat f(ap)
\quad\text{in }L^\infty(\mathbb R_p).
\]

The change of variable \(q=ap\), followed by \(t=\varepsilon^{-3/2}\), recovers assertion 1 through the exact Fourier criterion. This closes the cycle.

The stated reduction to a countable dense set of \(z\) follows from the uniform local Lipschitz estimate

\[
|\partial_z\mathscr R_\varepsilon(p,z)|
\leq\int_0^\infty\tau e^{-z\tau}\,d\tau=z^{-2},
\]

with the same bound for \(R_a\). After integration against \(\psi\), the bound is \(\|\psi\|_1z^{-2}\). Thus convergence on a dense set extends to every positive \(z\).

## Consequence for the memory route

Let \(\lambda(k)=4\sin^2(k/2)\) and let \(\mathcal K(k,z)\) be the exact thermodynamic scalar memory from the memory note. Away from the isolated points where \(\lambda(\varepsilon p)=0\), set

\[
\kappa_\varepsilon(p,z)
=\varepsilon^{1/2}\mathcal K(\varepsilon p,\varepsilon^{3/2}z).
\]

Then

\[
\mathscr R_\varepsilon(p,z)
=\frac{1}{z+[\lambda(\varepsilon p)/\varepsilon^2]\kappa_\varepsilon(p,z)}.
\]

The isolated exceptional points do not affect momentum integrals; there the resolvent itself remains well-defined. The exact necessary and sufficient target is therefore the convergence of these reciprocal expressions after integration against momentum tests. Pointwise convergence of \(\kappa_\varepsilon\) is sufficient under the conditions in the memory note, but is not necessary for this weak formulation. Nor can convergence of an average memory be substituted for convergence of the average reciprocal: the map is nonlinear.

The theorem resolves a topology issue, not the physical asymptotic. The outstanding analytic task is to derive the averaged joint resolvent limit from the XXX dynamics while keeping the momentum dependence that selects the stationary KPZ shape.
