# Midpoint-current obstruction for an exact charge shell

Date: 2026-10-29. Status: analytic consequence of the exact operator Gram and endpoint identities, not independently reviewed. No numerical computation was performed.

## Result

Let \(\mathcal K_n\) be the closed Hilbert–Schmidt susceptibility span of all real spectral parameters of the transfer charges with auxiliary spins \(s=1/2,1,\ldots,n/2\), and let

\[
\mathcal E_n=\mathcal K_n\ominus\mathcal K_{n-1},\qquad \mathcal K_0=\{0\}.
\]

For every \(q\in\mathcal E_n\), the full midpoint-gauge current satisfies

\[
\boxed{
\|j_{\mathrm{mid}}(q)\|^2
\geq\left[\frac14-\frac{8R_n}{3n^2}\right]\|q\|^2,
\qquad
R_n=\frac{(n+2)(2n-1)}{n(2n+1)}\leq\frac65.
}
\tag{1}
\]

In particular,

\[
\liminf_{n\to\infty}\inf_{0\ne q\in\mathcal E_n}
\frac{\|j_{\mathrm{mid}}(q)\|^2}{\|q\|^2}\geq\frac14.
\tag{2}
\]

The bound includes arbitrary spectral smearing and the reflection-odd sector. Thus exact projection away from all lower auxiliary spins does not produce a slow full current in this midpoint density gauge. This conclusion applies to one shell at a time. It neither bounds the current of arbitrary combinations of different shells nor excludes a different density gauge with a smaller current.

The subsequent [cross-shell estimate](cross-shell-current-bound.md) extends the obstruction to the full orthogonal high-spin tail. Together with the [peripheral-spectrum argument](midpoint-peripheral-spectrum.md), it yields a strictly positive current-to-susceptibility lower bound on the entire transfer-charge span in this same midpoint gauge.

## Bounded lowering operator

Use the anchored operator space and endpoint maps from [the full-current calculation](slow-charge-current.md). Put

\[
B=-iT^\dagger.
\]

Every transfer vector with shifted spin \(a=s+1/2\) satisfies

\[
BY_a(\lambda)=c_a(\lambda)Y_a(\lambda),
\qquad
c_a(\lambda)=\frac{\lambda}{\lambda^2+a^2},
\tag{3}
\]

where rescaling the charge to \(Y_a=X_a/\mathcal N_a\) does not affect the identity. The operator is bounded, since \(T^\dagger T=I/2\) implies \(\|B\|\leq1/\sqrt2\). Thus each closed span \(\mathcal K_n\) is \(B\)-invariant. On the complete transfer span, \(U^\dagger=-T^\dagger\).

The endpoint relations give, for an arbitrary linear combination rather than only a single eigenvector,

\[
\boxed{
\|j_{\mathrm{mid}}(q)\|^2
=\frac14\|q\|^2+\frac32\|Bq\|^2
+2\operatorname{Re}(q,B^2q)+\frac14\|P_2q\|^2.
}
\tag{4}
\]

Here \(P_2\) projects onto exact span two. One direct derivation sets \(A=T-U\), uses

\[
A^\dagger q=2iBq,
\qquad
\|Aq\|^2=\|q\|^2+2\|Bq\|^2+\|P_2q\|^2,
\]

and expands \(j_{\mathrm{mid}}=i(A-A^\dagger)q/2\). Equation (4) also follows by polarization of the full Gram formula in the linked note. Its mixed term has no fixed sign for general combinations, which is why the single-charge bound \(D\geq C/4\) cannot simply be assumed for a shell.

## Shell compression

Let \(P_n\) project onto \(\mathcal E_n\), and define

\[
B_n=P_nB|_{\mathcal E_n}.
\]

If \(q\in\mathcal E_n\), invariance of \(\mathcal K_{n-1}\) implies

\[
Bq=B_nq+q_<,\quad q_<\in\mathcal K_{n-1},
\qquad
(q,B^2q)=(q,B_n^2q).
\tag{5}
\]

The lower-spin part cannot return to \(\mathcal E_n\) upon another application of \(B\). Also \(\|Bq\|\geq\|B_nq\|\).

The exact orthogonalization in [the static-capacity calculation](static-charge-capacity.md) realizes \(\mathcal E_n\) by spectral coefficient functions \(g(\lambda)\). Up to a positive constant independent of Fourier frequency, its norm is

\[
\|q_g\|^2=\mathrm{const.}\int_{\mathbb R}
|\widehat g(k)|^2w_n(k)\,dk,
\qquad
w_n(k)=e^{-|k|}\frac{D_{n+1}(e^{-|k|})}{D_n(e^{-|k|})},
\tag{6}
\]

where

\[
D_n(x)=n(n+1)-(n-1)(n-2)x.
\]

The quotient by lower spins turns (3) into the simple multiplier action

\[
B_nq_g=q_{c_ag},\qquad a=\frac{n+1}{2}.
\tag{7}
\]

Indeed, the orthogonal projection of \(\int gY_a\) differs from it by an element of \(\mathcal K_{n-1}\), and \(B\) preserves that subspace. This is the point at which the exact shell differs from merely multiplying the original point charges by a small coefficient.

## Multiplier estimate

Put \(r_n(x)=D_{n+1}(x)/D_n(x)\). Its derivative has numerator \(-4(n+1)(n-1)\), so it is nonincreasing for \(0\leq x\leq1\), with

\[
\max r_n=\frac{n+2}{n},\qquad
\min r_n=\frac{2n+1}{2n-1}.
\]

Consequently

\[
\sqrt{\frac{w_n(k)}{w_n(p)}}
\leq\sqrt{R_n}\,e^{|k-p|/2}.
\tag{8}
\]

The Fourier convention is \(\widehat f(k)=\int e^{-ik\lambda}f(\lambda)d\lambda\). Since

\[
\widehat c_a(\ell)=-i\pi\operatorname{sgn}(\ell)e^{-a|\ell|},
\]

the weighted Young inequality applied to \(\widehat{c_ag}=\widehat c_a*\widehat g/(2\pi)\) gives

\[
\|B_n\|
\leq\frac{\sqrt{R_n}}{2\pi}
\int_{\mathbb R}|\widehat c_a(\ell)|e^{|\ell|/2}d\ell
=\frac{\sqrt{R_n}}{a-1/2}
=\frac{2\sqrt{R_n}}n.
\tag{9}
\]

This estimate first applies to smooth coefficient functions of compact support and extends by density to the shell Hilbert space. It controls the operator norm in the shell metric, including nearly dependent combinations.

## Current bound

Write \(C=\|q\|^2\), \(x=\|B_nq\|\), and \(\beta_n=2\sqrt{R_n}/n\). Equations (4)–(5), Cauchy–Schwarz and (9) imply

\[
\begin{aligned}
\|j_{\mathrm{mid}}(q)\|^2
&\geq\frac C4+\frac32x^2
-2\|B_n^\dagger q\|\,x\\
&\geq\frac C4+\frac32x^2-2\beta_n\sqrt C\,x\\
&\geq\left(\frac14-\frac23\beta_n^2\right)C.
\end{aligned}
\]

This proves (1). No estimate for the possibly larger lower-spin component \(q_<\) is needed, since its contribution in (4) is nonnegative.

The static capacity of this shell is asymptotic to \(1/(18n)\), while its midpoint full-current cost remains bounded away from zero relative to susceptibility. Static Gram–Schmidt orthogonalization therefore does not by itself supply the desired \(O(n^{-2})\) full-current estimate for a finite-frequency transport trial. The cross-shell possibility left by this single-shell argument is resolved by the linked extension. A controlled temporal gauge or a different internal density gauge must address the full operator current, beyond its conserved projection.
