# Exact correlation structure

Date: 2026-10-29. Scope: the continuous-time, infinite-temperature XXX chain specified in [the input](../input/98-xxx-stationary-kpz-scaling.md). This note gives analytic identities and a reformulation of the requested limit. It does not prove or disprove that limit. All statements below designated exact are derived here; no numerical calculation is used. The derivation has not undergone a separate independent review.

## Hilbert-space compression

Equip the local observable algebra with the tracial inner product

\[
\langle A,B\rangle_\tau=\tau(A^*B),\qquad q_x=2S_x^z.
\]

Its completion is a Hilbert space, and \(\langle q_x,q_y\rangle_\tau=\delta_{xy}\). Trace invariance makes \(U_tA=\alpha_t(A)\) a strongly continuous unitary group. Let \(V:\ell^2(\mathbb Z)\to L^2(\tau)\) be the isometry \(Ve_x=q_x\). Then

\[
K_t=V^*U_tV,\qquad \|K_t\|_{\ell^2\to\ell^2}\leq1.
\]

Translation invariance, reflection symmetry, and traciality identify its kernel with

\[
(K_t)_{xy}=\tau\!\left(q_x\alpha_t(q_y)\right)
=4C(x-y,t).
\]

At finite time the locality bound in the input makes this convolution kernel absolutely summable. Consequently its continuous Fourier multiplier is

\[
F(k,t)=4\sum_{x\in\mathbb Z}C(x,t)e^{-ikx},\qquad k\in\mathbb R/(2\pi\mathbb Z),
\]

and the contraction bound proves the exact estimate

\[
\boxed{|F(k,t)|\leq1\quad\text{for every }k,t.}
\]

In particular, this bound is uniform in time even though no uniform bound on \(\sum_x|C(x,t)|\) has been established. It does not assert that \(F(k,t)\) or \(C(x,t)\) is nonnegative. The other immediate exact identities are

\[
F(k,0)=1,\quad F(0,t)=1,\quad F(-k,t)=F(k,t)=F(k,-t)\in\mathbb R,
\]

\[
16\sum_x C(x,t)^2\leq1.
\]

The last inequality follows by projecting the unit vector \(U_tq_0\) onto the one-spin subspace. The time-reversal identity follows from trace invariance, which gives \(C(x,-t)=C(-x,t)\), followed by spatial reflection.

The compression is generally not a semigroup: \(K_{t+s}\neq K_tK_s\). The missing term is \(V^*U_t(1-VV^*)U_sV\), describing excursions into operators containing more than one nontrivial spin factor. A stochastic or scalar evolution law for \(C\) therefore requires additional information.

## Fourier criterion

For a candidate constant \(a>0\), write

\[
L_t=at^{2/3},\qquad
\mu_t=4\sum_xC(x,t)\delta_{x/L_t},\qquad
m_t(q)=F(q/L_t,t).
\]

Use \(\widehat\varphi(q)=\int e^{-iqu}\varphi(u)\,du\). Absolute summability at each finite time permits Fourier inversion and gives

\[
\mu_t(\varphi)=\frac1{2\pi}\int_{\mathbb R}\widehat\varphi(q)m_t(q)\,dq,
\qquad
|\mu_t(\varphi)|\leq\frac1{2\pi}\|\widehat\varphi\|_{L^1}.
\]

Evenness removes the otherwise harmless minus sign in the Fourier argument. Since \(|m_t|\leq1\), the requested conjecture is exactly equivalent to

\[
\boxed{m_t\overset{*}{\rightharpoonup}\widehat f_{\mathrm{KPZ}}
\quad\text{in }L^\infty(\mathbb R).}
\]

Indeed, weak-* convergence implies the Schwartz-test statement directly. Conversely the Schwartz-test statement supplies convergence against every Schwartz function in the Fourier variable, and density of \(\mathcal S(\mathbb R)\) in \(L^1(\mathbb R)\), together with the uniform bound, supplies convergence against every \(L^1\) function.

This yields three useful consequences without solving the identification problem.

* Every sequence \(t_n\to\infty\) has a subsequence for which \(m_{t_n}\) converges weak-* in \(L^\infty\). This uses weak-* compactness of its unit ball and separability of \(L^1\). Thus subsequential compactness in \(\mathcal S'\) is already available.
* To prove the conjecture it is sufficient to identify every subsequential multiplier limit as \(\widehat f_{\mathrm{KPZ}}\). Separate bounds on the total variation of the signed measures are unnecessary for this topology.
* Pointwise convergence \(m_t(q)\to\widehat f_{\mathrm{KPZ}}(q)\) for almost every \(q\) would be sufficient by dominated convergence, but is stronger than the target and is not obtained from it without additional regularity.

A subsequential inverse Fourier transform need not be a positive measure. Nor does the exact equality \(m_t(0)=1\) force its value at the single point zero to survive weak-* convergence. Mass can escape from the proposed spatial scale. These facts explain why compactness and susceptibility normalization alone do not identify a KPZ limit.

## Frequency representation

The unitary dilation proves operator-valued positive definiteness in time. For arbitrary finite vectors \(v_i\in\ell^2\) and times \(t_i\), the matrix formed from \(K_{t_i-t_j}\) is positive in the usual quadratic-form sense: its quadratic form is the squared norm of a sum of vectors \(U_{\pm t_i}Vv_i\), with the sign chosen according to the inner-product convention. Fourier transformation and continuity in \(k\) then show that, for every fixed \(k\), \(t\mapsto F(k,t)\) is a continuous positive-definite scalar function.

Bochner's theorem therefore supplies a probability measure \(\nu_k\) such that

\[
F(k,t)=\int_{\mathbb R}e^{i\omega t}\nu_k(d\omega)
=\int_{\mathbb R}\cos(\omega t)\nu_k(d\omega).
\]

The measure is symmetric because \(F(k,t)\) is real and even in time. In particular \(\nu_0=\delta_0\). This positivity concerns the frequency measure, not the fixed-time spatial kernel.

Define the physical spin current

\[
j_x=S_x^xS_{x+1}^y-S_x^yS_{x+1}^x.
\]

Direct commutation gives

\[
\frac{d}{dt}\alpha_t(S_x^z)=\alpha_t(j_{x-1}-j_x),\qquad
\tau(j_xj_y)=\frac18\delta_{xy}.
\]

Thus the Fourier mode of \(\dot q_x=2(j_{x-1}-j_x)\) has squared tracial norm per lattice site

\[
4|e^{-ik}-1|^2\frac18=1-\cos k.
\]

Equivalently, differentiating the local correlation twice at zero gives the exact frequency sum rule

\[
\boxed{\int\omega^2\nu_k(d\omega)=-\partial_t^2F(k,0)=1-\cos k.}
\]

The finite moment can also be obtained from the spectral theorem applied to long Fourier wave packets; the commutator above is the corresponding generator norm. In particular,

\[
0\leq1-F(k,t)\leq\frac{t^2}{2}(1-\cos k),
\]

by \(0\leq1-\cos r\leq r^2/2\). This constrains the microscopic short-time regime but gives no useful small error at \(k\asymp t^{-2/3}\): the right-hand side grows as \(t^{2/3}\).

## Current identity

Let

\[
g(x,t)=\tau\!\left(\alpha_t(j_x)j_0\right),\qquad
G(t)=\sum_xg(x,t).
\]

Locality makes these spatial sums and all polynomially weighted spin-correlation sums finite at each fixed time. Stationarity transfers one time derivative to the second factor with a minus sign. Together with the continuity equation this gives

\[
\partial_t^2C(x,t)=g(x-1,t)-2g(x,t)+g(x+1,t).
\]

For the normalized second spatial moment

\[
M_2(t)=4\sum_xx^2C(x,t)
\]

discrete summation by parts yields

\[
\boxed{M_2''(t)=8G(t),\qquad
M_2(t)=8\int_0^t(t-s)G(s)\,ds.}
\]

The initial conditions are \(M_2(0)=M_2'(0)=0\). On a periodic chain write \(J_L=\sum_{x=1}^Lj_x\). At fixed time, the thermodynamic limit satisfies

\[
G(t)=\lim_{L\to\infty}\frac1L\tau_L\!\left(\alpha_t^{(L)}(J_L)J_L\right),\qquad
G(0)=\frac18.
\]

Consequently

\[
M_2(t)=4\lim_{L\to\infty}\frac1L\tau_L\!\left[
\left(\int_0^t\alpha_s^{(L)}(J_L)\,ds\right)^2\right],
\qquad
\boxed{0\leq M_2(t)\leq\frac{t^2}{2}.}
\]

Positivity follows from the square. The upper bound follows from the triangle inequality in tracial Hilbert space, using \(\tau_L(J_L^2)/L=1/8\) for sufficiently large rings. No nonnegativity of \(C\) is used. The short-time normalization is \(M_2(t)=t^2/2+O(t^4)\).

A companion identity follows from the discrete Laplacian \(\Delta|x|=2\delta_{x0}\). Define

\[
M_1(t)=4\sum_x|x|C(x,t),\qquad A_t=\int_0^t\alpha_s(j_0)\,ds.
\]

The integral defining \(A_t\) is a well-defined quasilocal observable; it is the magnetization transported through the bond at the origin. Then

\[
\boxed{M_1(t)=4\tau(A_t^2)\geq0.}
\]

Both sides have second derivative \(8g(0,t)\) and vanishing value and first derivative at zero. This derivation avoids manipulating a divergent half-chain magnetization directly.

Neither identity supplies the uniform spatial-tail control needed to infer \(M_2(t)/(a^2t^{4/3})\to1\) or a limit of \(M_1(t)/(at^{2/3})\) from the specified Schwartz-test convergence. The current-variance identities remain exact statements even when those stronger limits fail.

## Constraint on a scaling limit

Temporal spectral positivity imposes one useful necessary condition on any proposed continuous, even spatial profile \(f\) in a scaling law with exponent \(2/3\): for each \(q\),

\[
s\longmapsto\widehat f\!\left(q|s|^{2/3}\right)
\]

must be positive definite in \(s\).

This follows even from the weak topology of the question. For \(s\neq0\), apply the Fourier criterion at time \(T|s|\), and change the Fourier variable, to obtain the weak-* limit

\[
F\!\left(\frac{q}{aT^{2/3}},Ts\right)
\overset{*}{\rightharpoonup}
\widehat f\!\left(q|s|^{2/3}\right).
\]

At \(s=0\) both sides are one. For a finite set of times, integrate the nonnegative temporal positive-definiteness quadratic form against an arbitrary nonnegative \(L^1\) function of \(q\). Pass to the weak-* limit term by term. The limiting quadratic form is nonnegative almost everywhere in \(q\), and continuity of \(\widehat f\) makes it nonnegative everywhere. This is the stated condition.

For a variance-one candidate,

\[
\widehat f(q|s|^{2/3})
=1-\frac{q^2}{2}|s|^{4/3}+o(|s|^{4/3})\qquad(s\to0).
\]

This nonanalytic temporal behavior is not contradicted by analytic finite-time microscopic correlations. In the hydrodynamic spectral scaling \(k=\varepsilon p\), \(\omega=\varepsilon^{3/2}\Omega\), the exact second frequency moment becomes

\[
\int\Omega^2\,\nu_{\varepsilon p}(\varepsilon^{3/2}d\Omega)
=\varepsilon^{-3}(1-\cos(\varepsilon p))
\sim\frac{p^2}{2\varepsilon}.
\]

Here the notation means the pushforward law of \(\Omega=\omega/\varepsilon^{3/2}\). Its second moment diverges, so passing two time derivatives through a proposed hydrodynamic limit is unjustified. Frequency sum rules do not furnish an immediate obstruction to KPZ scaling.

## Remaining gap

The microscopic problem has been reduced to identification of a uniformly bounded Fourier multiplier in a simultaneous small-momentum and long-time limit. The available exact structure proves compactness, normalization at finite time, temporal spectral positivity, and several current identities. It does not determine the limiting multiplier or exclude a different leading scale, including a logarithmic modification. The next substantial input must control the long-time transfer from the one-spin subspace into the rest of operator Hilbert space, or equivalently the appropriate low-frequency dynamical spectral measure. No argument in this note supplies that control.
