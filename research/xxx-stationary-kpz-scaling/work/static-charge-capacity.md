# Exact static contact capacity of the transfer-charge family

Date: 2026-10-29. Status: analytic optimization of the operator Hilbert–Schmidt kernel, not independently reviewed. No numerical integration or simulation was performed.

## Result

Allow every real spectral parameter and every auxiliary spin \(s=n/2\), \(n=1,\ldots,N\), in the specified scalar transfer-charge family. Let \(\mathcal C_N\) be the supremum of contact squared divided by susceptibility over its finite real linear combinations. Then

\[
\boxed{
\mathcal C_N=\frac{H_N}{18}+\frac{1+T_{N+1}}{36},
}
\]

\[
T_n=(n-2)(n+1)\int_0^1
\frac{x^{n-1}\,dx}{n(n+1)-(n-1)(n-2)x},
\qquad H_N=\sum_{n=1}^N\frac1n.
\tag{1}
\]

Here \(T_1=-1\), \(T_2=0\), and \(0\leq T_n\leq1/4\) for \(n\geq2\). In particular,

\[
\boxed{
\frac{H_N}{18}+\frac1{36}
\leq\mathcal C_N\leq
\frac{H_N}{18}+\frac5{144}.
}
\tag{2}
\]

For the shifted auxiliary-spin cutoff \(a=s+1/2\leq A\), one has \(N=\lfloor2A-1\rfloor\). The complete spectral-parameter and auxiliary-spin optimization therefore grows only as \((1/18)\log A\). Densifying this static family cannot produce faster growth in the auxiliary cutoff. This is a statement about the specified transfer-charge span, not an upper bound on the actual spin transport or on all possible conserved operators.

## Operator input and admissibility

Write

\[
a=s+\frac12,\qquad c_a=a^2-\frac14,\qquad
\mathcal N_a(\lambda)=\frac1{\lambda^2+a^2}.
\]

The physical Gram and contact are

\[
C(X_a(\lambda),X_b(\mu))
=\mathcal N_a(\lambda)\mathcal N_b(\mu)\kappa_{ab}(\lambda-\mu),
\]

\[
\mathcal A(X_a(\lambda))
=\frac{c_a\lambda}{3(\lambda^2+a^2)^2}.
\tag{3}
\]

The [mixed-spin kernel calculation](mixed-spin-kernel.md) proves, for \(a\leq b\),

\[
\kappa_{ab}(\tau)=\frac1{4ab}
\sum_{r=b-a+1}^{a+b-1}
\bigl[r^2-(b-a)^2\bigr]\bigl[(a+b)^2-r^2\bigr]
\frac{r}{r^2+\tau^2},
\tag{4}
\]

where the sum has step one. The contact formula is derived from the MPO density in [conserved-charge dressing](conserved-charge-dressing.md#an-exact-static-contact-witness) and its following transfer-family section. These operator-level identities are the only model-specific inputs needed for the capacity optimization.

Each fixed real \(\lambda\) and finite \(a\) is admissible. For completeness, positivity of the equal-spin singlet matrix and the positive-vector estimate give

\[
0<M_{aa}(0),\qquad
\lambda_{\max}(M_{aa}(0))
\leq\frac{(4a^2-1)^2}{8}<2a^4.
\]

The density-norm propagator is
\(I-M_{aa}(0)/(\lambda^2+a^2)^2\), so every one of its eigenvalues lies strictly between \(-1\) and \(1\) for every real \(\lambda\). Its fixed-parameter density series is exponentially Hilbert–Schmidt quasilocal. This argument does not require a gap uniform as \(|\lambda|\to\infty\) or \(a\to\infty\); the approximation below uses finite combinations before taking their supremum. The corresponding locality machinery is recorded in [the charge-locality note](charge-locality-rate.md).

## Fourier reduction

Rescale each charge by its nonzero scalar factor:

\[
Y_a(\lambda)=\frac{X_a(\lambda)}{\mathcal N_a(\lambda)}.
\]

Its Gram is the translation-invariant kernel \(\kappa_{ab}(\lambda-\mu)\), and its contact function is

\[
a_a(\lambda)=\frac{c_a\lambda}{3(\lambda^2+a^2)},
\qquad
\widehat a_a(k)=-\frac{i\pi c_a}{3}\operatorname{sgn}(k)e^{-a|k|}.
\tag{5}
\]

Use \(\widehat f(k)=\int e^{-ik\lambda}f(\lambda)d\lambda\). Label the shifted auxiliary spins by \(a=(n+1)/2\), and put \(z=e^{-|k|/2}\). Since \(\widehat{r/(r^2+\tau^2)}=\pi e^{-r|k|}\), define \(\widehat\kappa_{nm}(k)=\pi K_{nm}(z)\). For \(m\geq n\),

\[
K_{nm}(z)=\frac1{(n+1)(m+1)}
\sum_{j=1}^n
j(m-n+j)(n+1-j)(m+1+j)
z^{m-n+2j}.
\tag{6}
\]

The reduced contact vector is

\[
v_n(z)=\frac{n(n+2)}4z^{n+1}.
\]

Pointwise Fourier optimization gives

\[
\boxed{
\mathcal C_N=\frac19\int_0^\infty
v(e^{-q/2})^{\mathsf T}
K_N(e^{-q/2})^{-1}
v(e^{-q/2})\,dq.
}
\tag{7}
\]

This formula includes the factors of \(\pi\), both signs of \(k\), and the contact normalization in (5). For \(N=1\), \(K_{11}=3z^2/4\), so (7) gives \(\mathcal C_1=1/12\), recovering the fundamental-family capacity.

The Hilbert-space supremum in (7) equals the supremum over finite admissible charges. To see attainability, first restrict the optimal Fourier coefficient to a smooth compact interval bounded away from zero and infinity. Its inverse Fourier transform is Schwartz. The corresponding charge integral exists because \(\|Y_a(\lambda)\|^2=\kappa_{aa}(0)=c_a\) is independent of \(\lambda\). Truncating the smearing in \(\lambda\) and taking Riemann sums approximates its norm and contact by finite combinations of admissible point charges. Removing the Fourier cutoffs gives (7). Real odd smearings suffice because the contact transform is imaginary and odd; Hermiticity and reflection-odd restriction therefore lose no capacity.

## Exact auxiliary-spin orthogonalization

Set \(x=z^2\) and introduce

\[
D_n(x)=n(n+1)-(n-1)(n-2)x,
\qquad E_n(x)=D_n(x)+2(n+1).
\tag{8}
\]

For \(n\geq2\), define a triangular innovation of the Fourier charge family by

\[
Z_n=Y_n-p_nY_{n-1}+r_nY_{n-2},\qquad Y_0=0,
\]

\[
p_n=\frac{2n^2\sqrt x\,[(n+2)-(n-2)x]}{(n+1)D_n(x)},
\qquad
r_n=\frac{(n-1)xD_{n+1}(x)}{(n+1)D_n(x)},
\tag{9}
\]

and set \(Z_1=Y_1\). Direct substitution into the finite sum (6) gives

\[
\langle Z_n,Y_j\rangle_k=0\quad(j<n),
\qquad
\boxed{
\widetilde K_n(x)=\langle Z_n,Z_n\rangle_k
=\frac{n^2}{(n+1)^2}x\frac{D_{n+1}(x)}{D_n(x)}.
}
\tag{10}
\]

Every denominator is positive on \(0\leq x\leq1\). Thus the Fourier Gram is positive definite for every finite \(N\) and every real \(k\).

The two-step structure agrees with [Ilievski–Medenjak–Prosen, Section C, equations (S58)–(S62)](https://arxiv.org/html/1506.05049v2). Here (9)–(10) are finite algebraic identities of the now-proved kernel (4); no thermodynamic completeness claim is used. The apparent exceptional denominators in the original parametrization cancel in (9). For example \(p_2=16\sqrt x/9\), while the \(Y_0\) term is absent.

Applying the same triangular transformation to the contact gives

\[
\boxed{
w_n(x)=v_n-p_nv_{n-1}+r_nv_{n-2}
=\frac{nE_n(x)}{2(n+1)D_n(x)}x^{(n+1)/2}.
}
\tag{11}
\]

The formulas also hold for the first innovation. Therefore

\[
v^{\mathsf T}K_N^{-1}v
=\sum_{n=1}^N\frac{w_n^2}{\widetilde K_n}
=\frac14\sum_{n=1}^N
x^n\frac{E_n(x)^2}{D_n(x)D_{n+1}(x)}.
\]

Changing variables \(x=e^{-q}\) in (7) yields the exact capacity increment

\[
\boxed{
\Delta\mathcal C_n=
\frac1{36}\int_0^1
x^{n-1}\frac{E_n(x)^2}{D_n(x)D_{n+1}(x)}\,dx.
}
\tag{12}
\]

## Telescoping the increment

The integrand has the elementary decomposition

\[
\frac{E_n^2}{D_nD_{n+1}}
=\frac{n-2}{n}
-\frac{(n-2)(n+1)}{D_n}
+\frac{(n+1)(n+2)^2}{nD_{n+1}}.
\tag{13}
\]

Write \(J_n=\int_0^1x^{n-1}/D_n(x)dx\), so \(T_n=(n-2)(n+1)J_n\). The identity

\[
\int_0^1\frac{x^{n-1}}{D_{n+1}(x)}dx
=\frac{n(n-1)}{(n+1)(n+2)}J_{n+1}
+\frac1{n(n+1)(n+2)}
\]

converts (13) to

\[
36\Delta\mathcal C_n=\frac2n-T_n+T_{n+1}.
\tag{14}
\]

Summing and using \(T_1=-1\) proves (1). For \(n\geq2\),

\[
0\leq T_n\leq
\frac{(n-2)(n+1)}{n(4n-2)}\leq\frac14,
\]

which proves the uniform logarithmic bounds (2).

## Asymptotic constant

Set \(u=n(1-x)\) in \(T_n\). Then

\[
T_n=\frac{(n-2)(n+1)}{n^2}
\int_0^n
\frac{(1-u/n)^{n-1}}
{4-2/n+(1-3/n+2/n^2)u}\,du.
\]

Dominated convergence, with a split at \(u=n/2\), gives

\[
T_n=\int_0^\infty\frac{e^{-u}}{u+4}du+O(n^{-1})
=e^4E_1(4)+O(n^{-1}),
\]

where \(E_1(4)=\int_4^\infty e^{-v}dv/v\). Consequently

\[
\boxed{
\mathcal C_N=
\frac{\log N+\gamma_{\mathrm E}}{18}
+\frac{1+e^4E_1(4)}{36}+O(N^{-1}).
}
\tag{15}
\]

Equivalently, \(\Delta\mathcal C_n\sim1/(18n)\). The constant can also be read directly from (12): its boundary-layer integral is

\[
\int_0^\infty e^{-u}\left(\frac{u+6}{u+4}\right)^2du=2.
\]

Indeed, the two reciprocal integrals satisfy
\(\int e^{-u}/(u+4)\,du+\int e^{-u}/(u+4)^2\,du=1/4\).

## Transport implication and limit

For a fixed finite charge set, the small-field current overlap is

\[
\lim_{L\to\infty}\frac1L\omega_h(JQ)
=2h\,\mathcal A(Q)+O(h^3),
\]

with the source convention \(e^{2hM}\). Thus the optimized quadratic Mazur coefficient associated with this family is \(4\mathcal C_N\), growing as \((2/9)\log N\). This matches the coefficient suggested by the intermediate-string thermodynamic calculation, but the capacity result itself follows entirely from the operator Gram and contact. Passing to \(N=N(h)\) still requires uniform finite-field and locality estimates.

The result gives an upper as well as a lower answer to the static optimization question. Using all intermediate auxiliary spins, arbitrary real spectral parameters, or their transfer derivatives can improve constants relative to the sparse tower, but cannot exceed the logarithmic cutoff growth (2) within this span. A faster transport lower bound cannot be obtained merely by densifying these static charge choices while leaving the rest of the construction unchanged.

This does not bound additional conserved directions outside the specified transfer family, nonlinear product constructions, or momentum-dependent dynamical trial spaces. Nor does it determine the frequency dependence of the physical current resolvent: charge locality, finite-separation errors and the relevant joint limit remain separate. The stationary two-point KPZ profile is not fixed by this capacity calculation.
