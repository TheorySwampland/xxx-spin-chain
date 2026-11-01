# Actual memory and a Dirichlet lift for a singular source

Date: 2026-11-01. Status: exact resolvent and variational representation, with a positive packet bound for the selected stationary Ishimori flow, not independently reviewed. No numerical computation was performed.

The transported sources have a finite weak temporal form but generally do not belong to the \(L^2\) generator domain. Their actual memory can nevertheless be defined directly from compressed resolvents. It has a positive imaginary part and an exact Dirichlet representation retaining the full complementary dynamics. The explicit harmonic force then specifies the ultraviolet cancellation that every admissible domain lift must accomplish.

Applying this representation to the known positive packet estimate produces a nonzero lower resolvent bound at every Laplace parameter, including parameters where the earlier deficit estimate is vacuous. It still falls short of the cubic clock. The missing estimate is a bounded-norm lift whose full generator has size \(O(\delta^3)\), after the singular harmonic forces have canceled.

## Actual generator and source space

Let \(U_t=e^{t\mathsf A}=e^{itB}\) be the actual selected stationary Ishimori Koopman group on its complex physical \(L^2\) space, with

\[
B=-i\mathsf A=B^*.
\tag{1}
\]

No projected dynamics is substituted for \(U_t\). Let \(P\) project onto a finite-dimensional space of actual source observables, and put \(Q=I-P\). Choose an orthonormal basis in \(\operatorname{Ran}P\); a nonorthonormal source family can first be normalized using its positive Gram matrix.

Assume these source vectors lie in \(D(|B|^{1/2})\), and define their Hermitian first-moment form

\[
\Omega_{\alpha\beta}
=\langle |B|^{1/2}X_\alpha,
\operatorname{sgn}(B)|B|^{1/2}X_\beta\rangle.
\tag{2}
\]

The bounded fixed-parameter transported sources satisfy this hypothesis by the temporal moment estimate in [the current-drift calculation](transported-current-drift.md). The smooth packets below also have a finite first absolute moment: their proved squared-increment bound has small-time order at least \(t^{4/3}\), which gives every absolute spectral moment of order below \(4/3\). The stronger condition \(P\mathcal H\subset D(B)\) is not assumed.

## A Schur memory without an \(L^2\) force

For \(\operatorname{Im}z>0\), let

\[
\mathcal R(z)=(B-z)^{-1},\qquad
G(z)=P\mathcal R(z)P\big|_{\operatorname{Ran}P}.
\]

The matrix \(\operatorname{Im}G(z)\) is strictly positive, so \(G(z)\) is invertible. Define

\[
\boxed{\Sigma(z)=\Omega-zI-G(z)^{-1}.}
\tag{3}
\]

This definition uses only the actual full resolvent and the finite first-moment form. It is meaningful even when the putative force \(QBP\) is not an \(L^2\) operator.

Writing \(y=\operatorname{Im}z\), the full resolvent identity gives

\[
\operatorname{Im}G(z)
=yP\mathcal R(z)^*\mathcal R(z)P
=yG(z)^*G(z)
+yP\mathcal R(z)^*Q\mathcal R(z)P.
\]

Therefore

\[
\boxed{
\operatorname{Im}\Sigma(z)
=yG(z)^{-*}
P\mathcal R(z)^*Q\mathcal R(z)P
G(z)^{-1}\geq0.
}
\tag{4}
\]

The right side is an exact positive expression retaining the complement. It is not a norm estimate on an unregularized force.

The finite absolute first moment also fixes the large-frequency normalization. Along \(z=iy\),

\[
G(z)=-z^{-1}I-z^{-2}\Omega+o(y^{-2}),
\qquad
\Sigma(iy)\longrightarrow0.
\tag{5}
\]

For example, after multiplying the scalar spectral expansion remainder by \(z^2\), its integrand is \(\omega^2/(\omega-z)\). It tends to zero and is bounded in absolute value by \(|\omega|\). Dominated convergence proves the diagonal statement; polarization proves the matrix statement.

If the source vectors did belong to \(D(B)\), the usual block resolvent calculation would recover
\[
\Sigma(z)=(QBP)^*(QBQ-z)^{-1}(QBP).
\]
For the sources considered here, (3)–(4) are the appropriate definition and positivity statement. Writing the last display with an infinite-norm force would not supply an operator formula.

## Positive boundary energy

There is a separate representation that does not require even a finite first moment. For \(s>0\), put

\[
T_s=sI+s^{-1}B^2,
\qquad
C_s=P\,s(s^2+B^2)^{-1}P\big|_{\operatorname{Ran}P}.
\tag{6}
\]

The positive form of \(T_s\) has domain \(D(B)\). For every \(v\in\operatorname{Ran}P\),

\[
\boxed{
\langle v,C_s^{-1}v\rangle
=\min_{\substack{Y\in D(B)\\PY=v}}
\left[s\|Y\|_2^2+s^{-1}\|BY\|_2^2\right].
}
\tag{7}
\]

The admissible set is nonempty, and its unique minimizer is

\[
Y_*=s(s^2+B^2)^{-1}P\,C_s^{-1}v.
\tag{8}
\]

Indeed this vector belongs to \(D(B^2)\), satisfies \(PY_*=v\), and obeys
\(T_sY_*=PC_s^{-1}v\). Every other admissible vector differs by \(Z\in Q\mathcal H\); the cross term in the \(T_s\) form vanishes. This proves (7) without assuming that the boundary vector \(v\) itself is in the generator domain.

The matrix \(C_s\) equals \(\operatorname{Im}G(is)\). In general its inverse is not obtained by taking the imaginary part of \(G(is)^{-1}\). The matrix memory (3) and the positive boundary energy (7) are related exact descriptions, but they must not be interchanged by scalar algebra.

## Scalar memory and its optimal lift

Now take a real normalized source \(X\), so \(\|X\|_2=1\), and let \(P=|X\rangle\langle X|\). Complex conjugation reverses \(B\), making its scalar temporal spectral measure \(\mu_X\) symmetric. Define

\[
R_X(s)=\langle X,(s-\mathsf A)^{-1}X\rangle
=\int_{\mathbb R}\frac{s}{s^2+\omega^2}\,\mu_X(d\omega),
\qquad
M_X(s)=R_X(s)^{-1}-s.
\tag{9}
\]

Here \(R_X(s)>0\) and \(M_X(s)\geq0\). The scalar version of (7) gives

\[
\boxed{
M_X(s)=
\min_{\substack{Z\perp X\\X+Z\in D(B)}}
\left[s\|Z\|_2^2+s^{-1}\|B(X+Z)\|_2^2\right].
}
\tag{10}
\]

This is an actual complementary-memory variational problem. When \(X\notin D(B)\), setting \(Z=0\) gives an inadmissible trial rather than a closed approximation to the minimum.

Write

\[
q_s=\frac{s^2}{s^2+B^2},\qquad
r(s)=\langle X,q_sX\rangle=sR_X(s).
\]

The minimizing lift and correction are

\[
\boxed{Y_s=\frac{q_sX}{r(s)},\qquad Z_s=Y_s-X.}
\tag{11}
\]

Their two energy contributions are separately determined by the memory:

\[
\boxed{
s\|Z_s\|_2^2=\frac{M_X(s)+sM_X'(s)}2,
\qquad
s^{-1}\|BY_s\|_2^2=\frac{M_X(s)-sM_X'(s)}2.
}
\tag{12}
\]

To check this, use
\[
\int q_s(\omega)^2\,\mu_X(d\omega)
=r(s)-\frac s2r'(s),\qquad
\int\omega^2q_s(\omega)^2\,\mu_X(d\omega)
=\frac{s^3}{2}r'(s).
\]
Substitution into (11), together with \(M_X=s/r-s\), proves (12). In particular
\[
|sM_X'(s)|\leq M_X(s).
\tag{13}
\]
For a prospective power \(M_X(s)\sim Cs^{-\alpha}\), \(0<\alpha<1\), the correction norm and lifted-generator energy carry fractions \((1-\alpha)/2\) and \((1+\alpha)/2\) of the minimum. These fractions refer to the actual optimal lift, not an assumed bath model.

## Positive memory measure

For this scalar real source, \(\Omega=0\), \(G(is)=iR_X(s)\), and (3) gives
\[
\Sigma(is)=iM_X(s).
\]
Its positive imaginary part, symmetry, and normalization (5) give a symmetric positive measure \(\mathcal K_X\), with
\(\int(1+\omega^2)^{-1}\mathcal K_X(d\omega)<\infty\), such that

\[
\Sigma(z)=
\int_{\mathbb R}\frac{z}{\omega^2-z^2}\,
\mathcal K_X(d\omega),
\qquad
\boxed{
M_X(s)=
\int_{\mathbb R}\frac{s}{s^2+\omega^2}\,
\mathcal K_X(d\omega).
}
\tag{14}
\]

This is the paired form of the positive-imaginary-part representation: the odd subtraction terms cancel between \(\omega\) and \(-\omega\). The measure can have infinite total mass, so a finite force variance is not hidden in (14).

In fact,

\[
\boxed{
\mathcal K_X(\mathbb R)
=\lim_{s\to\infty}sM_X(s)
=\int_{\mathbb R}\omega^2\,\mu_X(d\omega),
}
\tag{15}
\]

with infinity allowed. To see the second equality, set
\(D_X(s)=1-sR_X(s)\). Then
\[
sM_X(s)=\frac{s^2D_X(s)}{1-D_X(s)},\qquad
s^2D_X(s)=\int\frac{s^2\omega^2}{s^2+\omega^2}\,\mu_X(d\omega).
\]
The numerator increases to the second moment and \(D_X(s)\to0\). Monotone convergence in (14) gives the first equality.

The positivity here concerns the actual memory itself. A difference between this memory and the memory of [the closed transported-form model](transported-form-resolvent.md) need not be positive. Such a comparison does not follow from (4).

## Compulsory harmonic cancellation

The [complementary-force calculation](compensated-source-force.md) makes the domain issue explicit. Take a real same-cut source
\[
X=\sum_\alpha a_\alpha W_j^z(\lambda_\alpha)
\]
normalized to unit \(L^2\) norm. Let \(\Pi_\ell\) project onto the reverse martingale component at \(j-1\) and spherical-harmonic degree \(\ell\) in the fresh spin \(n_{j-1}\). For every finite degree this projection of the \(L^q\) generator, \(1<q<2\), is an \(L^2\) vector. Set
\[
F_N=\sum_{\ell=3}^N\Pi_\ell B_qX,
\qquad
C_X=\frac{\kappa^2}{3}
\sum_{\alpha,\beta}\overline{a_\alpha}a_\beta
\mathcal K^-_{\lambda_\alpha\lambda_\beta}.
\]

The positive force kernel satisfies \(\mathcal K^-\geq\Gamma\), and the source normalization is \(a^*\Gamma a=3\). Hence \(C_X\geq\kappa^2\), and the exact harmonic sum is

\[
\boxed{
\|F_N\|_2^2
=C_X\left[H_N+H_{N+1}-1-\frac73\right]
=2C_X\log N+O(1).
}
\tag{16}
\]

Every displayed harmonic lies outside the entire translated transported-source span. In particular \(X\notin D(B)\), and (15) has infinite right side.

Let \(Y=X+Z\in D(B)\) be any admissible lift in (10). The consistent \(L^q\) generators give \(B_qZ=BY-B_qX\). Since
\[
\sum_{\ell=3}^N\Pi_\ell B_qZ
=\sum_{\ell=3}^N\Pi_\ell BY-F_N,
\qquad
\left\|\sum_{\ell=3}^N\Pi_\ell BY\right\|_2\leq\|BY\|_2,
\]
one obtains the necessary cancellation law

\[
\boxed{
\frac1{2\log N}
\left\|\sum_{\ell=3}^N\Pi_\ell B_qZ\right\|_2^2
\longrightarrow C_X,
}
\]

\[
\boxed{
\frac1{2\log N}
\left\langle F_N,\sum_{\ell=3}^N\Pi_\ell B_qZ\right\rangle
\longrightarrow-C_X.
}
\tag{17}
\]

The cross error is at most \(\|F_N\|_2\|BY\|_2=O(\sqrt{\log N})\). Thus a domain lift must cancel the evaluated ultraviolet coefficient, rather than merely remove a finite number of harmonic degrees. Adding a correction that separately belongs to \(D(B)\) cannot accomplish this, since \(D(B)\) is a linear space and \(X\notin D(B)\).

This statement concerns the correction's separate derivative. It does not say that the correction itself has large norm or is an unbounded random variable.

## Small-norm lifts can cancel infinite force energy

For any \(\eta>0\), set

\[
Y_\eta=\frac{q_\eta X}{r(\eta)},\qquad
Z_\eta=Y_\eta-X,\qquad
D_X(\eta)=1-r(\eta).
\]

These are admissible lifts, and spectral calculus gives

\[
\boxed{
\|Z_\eta\|_2^2\leq\frac{D_X(\eta)}{1-D_X(\eta)},
\qquad
\|BY_\eta\|_2^2
\leq\frac{\eta^2D_X(\eta)}{[1-D_X(\eta)]^2}.
}
\tag{18}
\]

For the first inequality, use \(q_\eta^2\leq q_\eta\); for the second use
\(\omega^2q_\eta(\omega)^2\leq\eta^2[1-q_\eta(\omega)]\). Since \(D_X(\eta)\to0\) as \(\eta\to\infty\), the correction norm can be arbitrarily small while it performs the entire cancellation in (17).

When \(X\) is bounded, the lift is bounded as well:
\[
q_\eta X=\frac\eta2\int_{\mathbb R}e^{-\eta|t|}U_tX\,dt.
\]
Its improved generator domain comes from time averaging. The correction \(Z_\eta\) generally remains outside \(D(B)\) on its own. Thus the ultraviolet harmonic divergence neither forbids domain lifts nor yields a lower bound on the low-frequency memory.

## An all-frequency packet lower bound

Take a nonzero real Schwartz function \(f\), fix \(\Lambda\ne0,\nu>0\), and use the giant parameters
\[
\lambda=\Lambda/\delta,\qquad \zeta=e^{-\nu\delta^2}.
\]
Let \(X_\delta\) be the axial component of
\(\sum_j\delta f(\delta^2j)W_j(\lambda,\zeta)\), normalized to unit norm. Its source norm before normalization is bounded above and below uniformly for small \(\delta\), by the exact white spatial Gram and its physical-spin projection.

The actual packet estimate in [the compensated-current note](compensated-source-current.md) implies, with \(L_\delta=\log(e/\delta)\),

\[
D_\delta(\eta):=1-\eta R_\delta(\eta)
\leq C\left[
\frac{\delta^4L_\delta}{\eta^2}
+\frac{\delta^{28/9}}{\eta^{4/3}}
\right].
\tag{19}
\]

Choose the smoothing scale \(\eta_\delta=\delta^{5/3}\). Then

\[
D_\delta(\eta_\delta)
\leq C\delta^{2/3}L_\delta,
\qquad
\eta_\delta^2D_\delta(\eta_\delta)
\leq C\delta^4L_\delta.
\tag{20}
\]

For the second estimate, the two terms are \(\delta^4L_\delta\) and \(\delta^{38/9}\).

Use \(q_{\eta_\delta}X_\delta\) as a trial in the actual positive resolvent variational formula. Its source contact is \(1-D_\delta(\eta_\delta)\), its norm is at most one, and its squared generator norm is at most
\(\eta_\delta^2D_\delta(\eta_\delta)\). Optimizing its scalar amplitude gives

\[
\boxed{
R_\delta(s)\geq
\frac{1-C_1\delta^{2/3}L_\delta}
{s+C_2\delta^4L_\delta/s},
\qquad s>0,
}
\tag{21}
\]

for sufficiently small \(\delta\). The constants are independent of \(s\); they may depend on the fixed packet and giant parameters. This is a positive bound on the actual source resolvent, with the complement retained through the domain lift. It is not the resolvent of a closed source model.

Equivalently,

\[
\boxed{
0\leq M_\delta(s)
\leq C L_\delta
\left[s\delta^{2/3}+\frac{\delta^4}{s}\right].
}
\tag{22}
\]

At \(s=\delta^3z\), the normalized lower bound has order
\(\delta^3R_\delta(\delta^3z)\gtrsim\delta^2/L_\delta\) for fixed \(z>0\). It is nonzero at each \(\delta\), but tends to zero and therefore does not prove a nontrivial critical profile.

## The remaining positive target

For this unit source the exact critical-scale memory problem is

\[
\boxed{
\delta^{-3}M_\delta(\delta^3z)
=\inf_{\substack{Z\perp X_\delta\\X_\delta+Z\in D(B)}}
\left[
z\|Z\|_2^2+
\delta^{-6}z^{-1}\|B(X_\delta+Z)\|_2^2
\right].
}
\tag{23}
\]

A bounded critical memory therefore requires a lift of bounded \(L^2\) norm whose actual generator has size \(O(\delta^3)\). The constructed lift in (20) has squared generator norm only \(O(\delta^4L_\delta)\). Its ultraviolet harmonic cancellation is exact, but its remaining dynamical energy is two powers too large at the desired clock.

The [profile-sensitive memory target](memory-route.md) specifies the stronger joint momentum-frequency function needed for the physical spin. Equations (10) and (23) give a positive way to seek that function without writing an unregularized force resolvent. They do not identify it. The evaluated harmonic force fixes what every lift must cancel; its temporal response after that cancellation remains the missing input.
