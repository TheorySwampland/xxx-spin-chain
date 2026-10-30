# Uniform Schatten bound for the stationary tangent

Date: 2026-10-29. Status: exact finite-auxiliary matrix lemma and uniform regularization estimate, not independently reviewed. No numerical calculation was performed.

The logarithmic stationary rapidity-derivative variance is compatible with uniform normalized Schatten \(L^p\) bounds for every \(p<2\). The finite-spin tangent has an explicit weak-\(L^2\) bound, and its singular part can be removed with an error tending to zero uniformly in auxiliary spin. The regularized tangent is a bounded function of two normalized auxiliary spins, so its classical limit follows from ordinary static spin convergence. No differentiated remote-tail estimate is required for these finite-matrix conclusions.

Applying the lemma to a stationary boundary carrier uses [the exact equal-spin pair representation](stationary-pair-matrix-law.md): for a rapidity increment \(h\), the pair is represented in normalized trace by \(S_A\) and \(R_{aa}(-h)S_BR_{aa}(-h)^\dagger\), with \(R_{aa}(0)\) equal to the flip. That representation is proved separately; the finite-matrix estimates below require no spatial-tail approximation.

## Finite auxiliary setup

Let \(s=a-1/2\), \(a\in\{1,3/2,2,\ldots\}\), and work on \(V_s\otimes V_s\), with

\[
\tau_a(X)=\frac{\operatorname{Tr}X}{4a^2},
\qquad
\|X\|_{p,a}=\tau_a(|X|^p)^{1/p}.
\]

The two spin vectors commute with one another. Put

\[
L=S_A+S_B,
\qquad C=S_A\times S_B,
\qquad M=2a-1.
\]

The total-spin decomposition is multiplicity free:

\[
V_s\otimes V_s=\bigoplus_{J=0}^{M}V_J,
\qquad L^2P_J=J(J+1)P_J,
\qquad \operatorname{rank}P_J=2J+1.
\]

Write \(H_0=0\), \(H_J=\sum_{n=1}^J n^{-1}\), and define

\[
G=\sum_{J=0}^{M}2H_JP_J,
\qquad
\boxed{D^\alpha=-i[G,S_A^\alpha].}
\tag{1}
\]

The sign in (1) is the convention for the stationary fused-\(R\) tangent. Reversing rapidity reverses \(D\) and leaves all norm statements unchanged.

## Adjacent total-spin block

The operator \(S_A\) transforms as a vector under total spin. Its matrix blocks therefore vanish unless \(|J-J'|\leq1\). The diagonal blocks drop out of the commutator in (1), and

\[
\boxed{
P_{J+1}D^\alpha P_J
=-\frac{2i}{J+1}P_{J+1}S_A^\alpha P_J.
}
\tag{2}
\]

In particular,

\[
\|P_{J+1}D^\alpha P_J\|_{\rm op}
\leq\frac{2a}{J+1},
\qquad
\operatorname{rank}(P_{J+1}D^\alpha P_J)\leq2J+1.
\tag{3}
\]

These two elementary estimates already give the required uniform summability. If \(V^\alpha=\sum_JP_{J+1}D^\alpha P_J\), then \(D^\alpha=V^\alpha+(V^\alpha)^\dagger\). Distinct blocks of \(V\) have orthogonal domains and orthogonal ranges, so

\[
\tau_a(|V^\alpha|^p)
\leq\frac{(2a)^p}{4a^2}
\sum_{n=1}^{M}(2n-1)n^{-p}
\leq\frac2{2-p},\qquad1<p<2.
\]

The Schatten triangle inequality consequently gives

\[
\boxed{\|D^\alpha\|_{p,a}^p\leq\frac{2^{p+1}}{2-p}.}
\tag{4}
\]

The next calculation strengthens (4) and identifies the complete vector-radius law.

## Exact radial spectrum

The flip changes the sign of \(S_A-S_B\) and acts by a scalar on each \(V_J\). Hence

\[
P_JS_A^\alpha P_J=\frac12P_JL^\alpha P_J.
\]

Define \(t_J^\pm\) by

\[
\sum_\alpha P_JS_A^\alpha P_{J\pm1}S_A^\alpha P_J=t_J^\pm P_J.
\]

The Casimir and Hermiticity give

\[
t_J^++t_J^-=a^2-\frac14-\frac{J(J+1)}4,
\qquad
(2J+1)t_J^+=(2J+3)t_{J+1}^-,
\]

with \(t_0^-=0\). These relations determine the strengths explicitly:

\[
t_J^+=\frac{(J+1)[4a^2-(J+1)^2]}{4(2J+1)},
\qquad
t_J^-=\frac{J(4a^2-J^2)}{4(2J+1)}.
\tag{5}
\]

The rotational scalar \(Q=\sum_\alpha(D^\alpha)^2\) is diagonal in total spin. Substituting (2) and (5) gives

\[
\boxed{
Q=\sum_{J=0}^{M}q_JP_J,
\qquad
q_0=4a^2-1,
\qquad
q_J=\frac{4a^2}{J(J+1)}-1\quad(J\geq1).
}
\tag{6}
\]

The tracial weight of \(q_J\) is \((2J+1)/(4a^2)\). Since these eigenvalues decrease with \(J\), their tail can be bounded directly. If the largest included index is \(J\geq1\), its cumulative weight is \((J+1)^2/(4a^2)\), while \(Q>t^2\) implies \(1+t^2<4a^2/[J(J+1)]\). For \(J=0\), the same estimate is immediate from \(q_0\). Therefore

\[
\boxed{
\tau_a(\mathbf1_{\{Q>t^2\}})
\leq\min\left(1,\frac2{1+t^2}\right),\qquad t\geq0.
}
\tag{7}
\]

Because \((D^\alpha)^2\leq Q\), the min–max principle gives the same spectral-tail upper bound for \(|D^\alpha|\). For \(0<p<2\), operator monotonicity of \(x^{p/2}\), followed by integration of (7), also yields

\[
\boxed{
\tau_a(|D^\alpha|^p)
\leq\tau_a(Q^{p/2})
\leq2\Gamma(1+p/2)\Gamma(1-p/2).
}
\tag{8}
\]

As \(a\to\infty\), the radius \(Q\) has limiting density

\[
\boxed{\frac{dr}{(1+r)^2},\qquad r\geq0.}
\tag{9}
\]

Indeed (6) is a Riemann sum with \(J/(2a)\) having limiting density \(2x\,dx\) on \([0,1]\), and \(r=x^{-2}-1\). The uniform tail (7) makes every moment of order \(p/2<1\) uniformly integrable, so

\[
\tau_a(Q^{p/2})\longrightarrow
\Gamma(1+p/2)\Gamma(1-p/2).
\tag{10}
\]

At the excluded endpoint \(p=2\), (5) instead gives the exact logarithm

\[
\boxed{
\|D^\alpha\|_{2,a}^2
=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
}
\tag{11}
\]

This matches the stationary derivative variance obtained from the exact mixed-spin kernel in [the rapidity-flow note](rapidity-flow-limit.md).

## Uniform finite difference

Set \(F(h)=R_{aa}(-h)R_{aa}(0)^\dagger\), with the fused-\(R\) convention in [the pair-law note](stationary-pair-matrix-law.md) and the derivative sign in (1). Its total-spin eigenphases obey

\[
\frac{f_{J+1}(h)}{f_J(h)}
=\frac{J+1-ih}{J+1+ih}.
\]

Thus the Hermitian difference quotient

\[
D_h^\alpha=\frac{F(h)S_A^\alpha F(h)^\dagger-S_A^\alpha}{h}
\qquad(h\ne0)
\]

has no diagonal total-spin block, and

\[
\left\|P_{J+1}D_h^\alpha P_J\right\|
\leq\frac{2a}{\sqrt{(J+1)^2+h^2}}
\leq\frac{2a}{J+1}.
\tag{12}
\]

More precisely, the rotational scalar \(Q_h=\sum_\alpha(D_h^\alpha)^2\) has eigenvalues

\[
(Q_h)_J
=\frac{4t_J^+}{(J+1)^2+h^2}
+\frac{4t_J^-}{J^2+h^2},
\tag{13}
\]

where the second term is zero at \(J=0\). Equations (6) and (13) imply \(0\leq Q_h\leq Q\). Consequently every weak-\(L^2\) and \(L^p\) estimate in (7)–(8) holds uniformly for \(D_h\), for all real \(h\ne0\).

The exact component variance is

\[
\|D_h^\alpha\|_{2,a}^2
=\frac1{6a^2}\sum_{n=1}^{2a-1}
\frac{n(4a^2-n^2)}{n^2+h^2}.
\tag{14}
\]

## Bounded regularization

The spin commutator has the exact sign

\[
[L^2,S_A^\alpha]=2iC^\alpha.
\]

On each adjacent total-spin block, the sum of the two Casimir eigenvalues is \(2(J+1)^2\). Comparing with (2) proves

\[
\boxed{\{L^2,D^\alpha\}=4C^\alpha.}
\tag{15}
\]

Let

\[
A=L^2/a^2,\qquad C_n=C/a^2,
\]

and, for \(\varepsilon>0\), define

\[
\boxed{
D_\varepsilon^\alpha
=4\int_0^\infty
e^{-u(A+\varepsilon I)}C_n^\alpha
e^{-u(A+\varepsilon I)}\,du.
}
\tag{16}
\]

This norm-convergent integral solves
\(\{A+\varepsilon I,D_\varepsilon^\alpha\}=4C_n^\alpha\), and
\(\|D_\varepsilon^\alpha\|\leq2\|C_n^\alpha\|/\varepsilon\leq4/\varepsilon\).
On a raising block with \(n=J+1\),

\[
P_{J+1}D_\varepsilon^\alpha P_J
=\frac{n^2}{n^2+\varepsilon a^2}
P_{J+1}D^\alpha P_J.
\tag{17}
\]

Hence the residual multiplier is exactly
\(\varepsilon a^2/(n^2+\varepsilon a^2)\).

For completeness, put \(T=a\sqrt\varepsilon\). The block estimate and the Schatten triangle inequality give

\[
\|D^\alpha-D_\varepsilon^\alpha\|_{p,a}^p
\leq2^{2p-1}a^{p-2}
\sum_{n\geq1}n^{1-p}
\left(\frac{T^2}{n^2+T^2}\right)^p.
\tag{18}
\]

For \(1<p<2\), the summand extended to positive real \(n\) is decreasing. Its integral is

\[
\int_0^\infty x^{1-p}
\left(\frac{T^2}{x^2+T^2}\right)^p dx
=\frac{T^{2-p}}2
\mathrm B\left(\frac{2-p}2,\frac{3p-2}2\right).
\]

This comparison is valid also when \(T<1\), so no restriction relating \(a\) to \(\varepsilon\) is needed. Consequently

\[
\boxed{
\|D^\alpha-D_\varepsilon^\alpha\|_{p,a}^p
\leq C_p\varepsilon^{(2-p)/2},
\qquad
C_p=2^{2p-2}
\mathrm B\left(\frac{2-p}2,\frac{3p-2}2\right).
}
\tag{19}
\]

## Static classical limit

For fixed \(\varepsilon>0\), (16) is a bounded continuous functional of \(S_A/a,S_B/a\). The bounds \(0\leq A<4I\) and \(\|C_n^\alpha\|\leq2\) permit uniform polynomial approximation of the integral after first truncating its exponentially small large-\(u\) tail. Ordinary normalized spin-trace convergence therefore applies to \(D_\varepsilon\), jointly with every bounded polynomial in the normalized auxiliary spins.

Let \(n,m\) be independent uniform unit vectors. The limiting regularized tangent is

\[
d_\varepsilon(n,m)
=\frac{2(n\times m)}{|n+m|^2+\varepsilon}.
\tag{20}
\]

Equation (19) then permits \(\varepsilon\downarrow0\) in \(L^p\), \(1<p<2\), giving

\[
\boxed{d(n,m)=\frac{n\times m}{1+n\cdot m}.}
\tag{21}
\]

The antipodal set has product spherical measure zero. Conditionally on \(n\), the vector \(d\) lies in \(T_nS^2\), has uniform angular direction, and has density

\[
\boxed{\frac{d^2v}{\pi(1+|v|^2)^2}.}
\tag{22}
\]

This follows directly from \(|d|^2=(1-z)/(1+z)\) and the uniform law of \(z=n\cdot m\). It agrees with the radial limit (9).

The approximation (19), ordinary bounded static convergence at fixed \(\varepsilon\), and the corresponding classical \(L^p\) approximation show convergence of the component norms themselves. Rotational invariance gives the explicit limit

\[
\boxed{
\tau_a(|D^\alpha|^p)\longrightarrow
\frac{\Gamma(1+p/2)\Gamma(1-p/2)}{p+1},
\qquad1<p<2.
}
\tag{22a}
\]

The denominator is the sphere average \(\mathbb E|u_z|^p=1/(p+1)\); the radial moment is (10).

The passage from the bounded regularization to the tangent also works for traces of bounded auxiliary observables times products of tangent-component exponentials. For example,
\(\|e^{itD^\alpha}-e^{itD_\varepsilon^\alpha}\|_{p,a}\leq |t|\|D^\alpha-D_\varepsilon^\alpha\|_{p,a}\).
This specifies a bounded-test joint distribution statement without claiming finite joint moments of order two or higher.

## Stationary scaling consequence

By the exact stationary pair representation, the same bounds apply to the microscopic boundary rapidity derivative and its difference quotients. With \(\xi_\delta=\delta a\), \(\lambda=y/\delta\), and normalized carrier \(N_\delta=B_{a,\lambda}/a\), the scaled tangent is represented by \(D/\xi_\delta\). Thus, for \(1<p<2\),

\[
\|\partial_yN_\delta^\alpha\|_p
\leq\frac{C_p'}{\xi_\delta},
\qquad
\left\|\frac{N_\delta^\alpha(y+h)-N_\delta^\alpha(y)}h\right\|_p
\leq\frac{C_p'}{\xi_\delta},
\tag{23}
\]

uniformly in the microscopic spacing and in nonzero real \(h\). The component weak-\(L^2\) bound is

\[
\tau\bigl(\mathbf1_{\{|\partial_yN_\delta^\alpha|>t\}}\bigr)
\leq\min\left(1,\frac2{1+\xi_\delta^2t^2}\right).
\tag{24}
\]

The limiting conditional tangent density is
\(\xi^2/[\pi(1+\xi^2|v|^2)^2]\) on the carrier tangent plane, agreeing with [the stationary classical tangent](noise-transform-tangent.md). Its infinite second moment is preserved; this argument supplies a stationary subquadratic-moment statement, not an \(L^2\) derivative or a physical-time scaling limit.
