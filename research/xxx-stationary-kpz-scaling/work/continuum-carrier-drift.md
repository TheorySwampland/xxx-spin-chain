# Euler drift of the continuum carrier transformation

Date: 2026-10-29. Status: direct continuum susceptibility argument and packet-corrector limit, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Let \(T_\xi=\mathcal T_{\xi,0}\) be the [Gaussian-noise-preserving carrier transformation](orientation-noise-transform.md), with \(\xi>0\) fixed. Write \(q=\dot W\) for the physical Pauli white-noise density and

\[
B_\xi(u)=2\xi N_{\xi,0}(u),\qquad
v_\xi=\frac{4\xi^2}{3}.
\]

In the spin-one translation-susceptibility Hilbert space defined below,

\[
\boxed{
D_\xi:=B_\xi-v_\xi q
\in\overline{\operatorname{Ran}(I-T_\xi)}.
}
\tag{1}
\]

The proof is entirely within the continuum noise model. It does not require a quantum auxiliary-size estimate uniform in the number of transformation iterates.

For a smooth compactly supported scalar test \(f\), define the normalized Pauli packet

\[
W_N(f)=N^{-1/2}\int_{\mathbb R}f(u/N)\,dW(u).
\]

Then the discrete transformation has the strong Euler limit

\[
\boxed{
\sup_{|t|\leq T}
\left\|T_\xi^{\lfloor Nt\rfloor}W_N(f)
-W_N\bigl(f(\,\cdot+v_\xi t\,)\bigr)\right\|_{L^2(\gamma)}
\longrightarrow0
\qquad(N\to\infty).
}
\tag{2}
\]

The transformation sends the field toward decreasing backward coordinate; the plus sign in the shifted packet test is the dual convention. The iteration index in (2) is the number of carrier transformations, not Hamiltonian time.

The key input is a large-carrier weak limit with its full remote tail retained:

\[
\boxed{
T_R\rightharpoonup-\frac13I+\frac43P_q
\qquad(R\to\infty)
}
\tag{3}
\]

on the spin-one susceptibility sector. Here \(P_q\) projects onto the physical white-noise spin density. The local rotation average alone gives only \(-I/3\); the second term comes from spatial separations of order \(R^2\).

## Susceptibility space for white noise

Let \(\gamma\) be three-component white-noise measure on the line, and let \(\tau_x\) translate an observable by \(x\). A local cylinder depends on finitely many smooth noise packets supported in a bounded interval. For centered local observables define

\[
(A,C)_0=\int_{\mathbb R}
\mathbb E_\gamma[\overline A\,\tau_xC],dx.
\tag{4}
\]

For local cylinders the covariance vanishes when their supports are disjoint. Positivity follows from the zero-frequency spectral density of translations. Quotienting the zero-norm vectors and completing defines the susceptibility Hilbert space. Restrict to the spin-one isotypic sector under simultaneous rotations of the three noise components.

The white-noise density is a legitimate vector in this quotient even though it is not a pointwise random variable. Choose any smooth compactly supported \(g\) with \(\int g=1\), and represent \(q^\alpha\) by \(W^\alpha(g)\). Then

\[
\|q^\alpha\|_0^2=1,
\]

and different choices of \(g\) give the same quotient vector. For a local vector observable \(A\) supported in \(I\),

\[
(q^\alpha,A)_0
=\mathbb E[W^alpha(I)A].
\tag{5}
\]

The local smooth bounded spin-one cylinders form a dense core. Spin-one projection can be performed by averaging over the compact rotation group, preserving locality and bounded smooth-cylinder approximation.

Each fixed \(T_R\) commutes with spatial translations and preserves \(\gamma\). It maps the local core into susceptibility-admissible observables. Indeed its dependence on a remote incoming carrier can be truncated with an exponentially small \(L^2\) error at fixed \(R\), by the carrier synchronization estimate. A local observable supported on an interval of length \(L\) has susceptibility norm at most \(\sqrt{2L}\) times its ordinary \(L^2\) norm. Summing the exponentially decaying conditional-expectation increments therefore gives convergence in susceptibility norm. The inverse map has the corresponding future-tail estimate by the reversed Burke construction.

It follows that \(T_R\) and its inverse extend as mutually inverse unitaries on (4). All labels commute there, as they do on the underlying noise algebra.

## Current covariance and spin projection

The zero-rapidity carrier satisfies

\[
dN_R=\frac1R P_{N_R}dW-\frac{N_R}{R^2}du.
\]

Its stationary covariance is

\[
\mathbb E[N_R^\alpha(u)N_R^\beta(v)]
=\frac{\delta_{\alpha\beta}}3e^{-|u-v|/R^2}.
\]

The stationary stochastic convolution of the linear drift also gives

\[
\mathbb E[N_R^\alpha(u)\,dW^\beta(v)]
=\delta_{\alpha\beta}\frac{2}{3R}
e^{-(u-v)/R^2}\mathbf1_{v<u}\,dv.
\tag{6}
\]

Here \(\mathbb E P_{N_R}=2I/3\). Consequently

\[
\boxed{
(q^\alpha,B_\xi^\beta)_0
=\delta_{\alpha\beta}\frac{4\xi^2}{3},
\qquad
\|B_\xi^\alpha\|_0^2=\frac{8\xi^4}{3}.
}
\tag{7}
\]

Thus \(D_\xi^\alpha\perp q\), and
\(\|D_\xi^\alpha\|_0^2=8\xi^4/9\).

The exact noise transformation is the continuity identity

\[
\boxed{T_Rq-q=-\partial_uB_R.}
\tag{8}
\]

A spatial derivative is null in the susceptibility quotient, so every \(T_R\) fixes the spin vector \(q\).

## Frozen-carrier limit on a fixed interval

Set \(Y=T_RW\), and let \(N=N_R(W)\). Its output equation is

\[
dY=O_NdW+\frac{2N}{R}du,
\qquad O_n=2nn^{\mathsf T}-I.
\tag{9}
\]

On a fixed interval \([b,b+L]\), the incoming \(N_b\) is uniform and independent of the fresh input increments. Also

\[
\mathbb E|N_u-N_b|^2
=2(1-e^{-(u-b)/R^2})\leq\frac{2L}{R^2}.
\]

Itô isometry and the bounded drift in (9) therefore make each local output packet converge in \(L^2\) to the same input packet rotated by the fixed matrix \(O_{N_b}\). The error is \(O_L(R^{-1})\). The assertion extends to fixed smooth bounded cylinders, and to the finitely many overlaps needed below.

Up to a scalar spinor phase, \(O_n\) is a rotation by \(\pi\) about \(n\). For a spin-one observable \(A\), equivariance and uniformity give

\[
\boxed{
\mathbb E_n A(O_nW)=-\frac13A(W).
}
\tag{10}
\]

When a detector interval partly precedes the source interval, freeze the carrier at the leftmost endpoint of their union. It is then independent of all noise used by either observable. This proves the same limit for every fixed relative displacement, without assuming independence of the carrier at an interior cut.

## Exact source and detector

Let \(A\) be a spin-one source supported in \(I=[0,L]\). By rotation covariance and multiplicity one of the spin-one spherical harmonics,

\[
\mathbb E[A(Y_I)\mid N_0=n]=\kappa_A(R)n^alpha
\tag{11}
\]

for its selected component. Write \(a_A=(q^\alpha,A)_0\).
The output boundary \(N_L\) is independent of \(Y_I\) by Burke factorization. Since

\[
W(I)-Y(I)=2R(N_L-N_0),
\]

one obtains the exact source formula

\[
\boxed{
\frac{\kappa_A(R)}3
=\frac1{2R}\left[
a_A-\mathbb E[A(Y_I)W^\alpha(I)]
\right].
}
\tag{12}
\]

The frozen-carrier limit makes the mixed term tend to \(-a_A/3\), so

\[
R\kappa_A(R)\longrightarrow2a_A.
\tag{13}
\]

For a detector \(C\) supported in \([0,M]\), define

\[
h_C(R)=\mathbb E[\overline{C(W)}N_M^\alpha],
\qquad a_C=(C,q^\alpha)_0.
\]

The incoming \(N_0\) is independent of \(C(W)\). The same exchange identity gives

\[
\boxed{
h_C(R)=\frac1{2R}\left[
a_C-\mathbb E[\overline{C(W)}Y^\alpha([0,M])]
\right],
\qquad
Rh_C(R)\longrightarrow\frac23a_C.
}
\tag{14}
\]

These identities determine the remote source strength from a finite interval. No uncontrolled large-distance approximation enters them.

## Summing the remote tail

In \((C,T_RA)_0\), put the detector at \([x,x+M]\). If \(x\geq L\), the detector lies in fresh input noise after all noise used by the transformed source, so the covariance vanishes. For \(-M\leq x\leq L\), the fixed-interval limit (10) gives the contact contribution

\[
-\frac13(C,A)_0.
\]

For the entire remaining past tail, write \(x=-M-d\), \(d\geq0\). First condition the transformed source on its incoming carrier using (11), and then propagate rank one through the empty gap. This is exact:

\[
\boxed{
\mathbb E[\overline{C_x(W)}A(Y_I)]
=\kappa_A(R)e^{-d/R^2}h_C(R).
}
\tag{15}
\]

The complete remote integral is therefore

\[
\int_0^\infty\kappa_A(R)e^{-d/R^2}h_C(R)\,dd
=R^2\kappa_A(R)h_C(R)
\longrightarrow\frac43a_Ca_A.
\]

Since \(\|q^\alpha\|_0=1\), this is \((4/3)(C,P_qA)_0\). Adding contacts proves (3) on the local spin-one core. The unitary norm bound extends the weak limit to the completed sector. In particular, the common fixed space of all zero-rapidity transformations is exactly the physical spin space.

## Rectangle identity and residual range closure

Commutation of the noise maps and (8) give

\[
\partial_u\bigl[(I-T_R)B_\xi-(I-T_\xi)B_R\bigr]=0.
\]

The bracket is a centered stationary \(L^2\) random field. A field with zero spatial derivative is translation invariant; ergodicity of white-noise translations makes it a deterministic constant, and centering makes that constant zero. Thus

\[
\boxed{(I-T_R)B_\xi=(I-T_\xi)B_R.}
\tag{16}
\]

Let \(P_\xi\) be the orthogonal projection onto \(\ker(I-T_\xi)\) in susceptibility. The transformations commute, so (16) implies

\[
(I-T_R)P_\xi D_\xi=0
\qquad(R>0).
\]

The weak limit (3) forces \(P_\xi D_\xi\) into the physical spin space. It is orthogonal to that space because \(D_\xi\perp q\) and \(T_\xi q=q\). Hence \(P_\xi D_\xi=0\). The range-closure identity for a unitary proves (1).

This proves absence of an invariant residual component. It does not assert an actual bounded coboundary, a spectral gap at one, or a rate uniform in any later small-label limit.

## Packet corrector and Euler translation

For a fixed admissible density \(C\), write

\[
C_N(g)=N^{-1/2}\int g(u/N)C(u)\,du.
\]

If its covariance is integrable, the packet norm satisfies

\[
\|C_N(g)\|_2^2\longrightarrow\|C\|_0^2\|g\|_2^2.
\tag{17}
\]

The same statement holds for a sum of an exponentially localized density and a white-noise density; the latter contributes its delta covariance directly.

By (1) and density of the local core, for any \(\varepsilon>0\) choose a fixed local spin-one density \(C\) such that

\[
E=D_\xi-(I-T_\xi)C,
\qquad\|E\|_0\leq\varepsilon.
\tag{18}
\]

The residual has the admissible covariance required by (17), because \(T_\xi C\) has exponentially decaying tails at this fixed label. Introduce

\[
F_N(f)=W_N(f)+\frac1N C_N(f').
\]

Equation (8) implies

\[
(T_\xi-I)W_N(f)
=\frac1N(B_\xi)_N(f').
\]

If \(\tau_{-v_\xi}\) shifts the field by \(-v_\xi\), then
\(\tau_{-v_\xi}W_N(f)=W_N(f(\cdot+v_\xi/N))\).
Taylor expansion of the smooth packet test, together with (18), gives

\[
\boxed{
\|(T_\xi-\tau_{-v_\xi})F_N(f)|_2
\leq\frac1N\|E_N(f')\|_2+O_{C,f}(N^{-2}).
}
\tag{19}
\]

Both transformations are unitary and commute with spatial translation. Telescoping (19) over at most \(NT\) steps yields a limiting upper bound
\(T\varepsilon\|f'\|_2\).
The corrector itself has norm \(O(N^{-1})\), and the integer-rounding translation error vanishes. The same argument with inverse transformations handles negative iteration times. Finally send \(\varepsilon\downarrow0\); this proves (2).

The argument fixes the carrier label and corrector before sending \(N\to\infty\). It provides no quantitative Euler convergence rate, but its strong packet conclusion is sufficient for first-chaos variance saturation of the cumulative cut carrier. That reconstruction is developed separately in the continuum spin-chain packet note.

## Scope

The direct continuum weak limit (3), range closure (1), and Euler translation (2) supply the transform-index analogue of hydrodynamic drift at every fixed positive label. They require the entire remote tail and do not follow from the local \(\pi\)-rotation average alone.

The physical regularized time flow commutes with these transformations. Consequently a static strong packet reconstruction obtained from (2) can be transported by that time flow with exactly the same error, even at growing time sequences. This is the route to a controlled relation between long-wave physical spin and the auxiliary-index Ishimori chain. It does not equate their point-cut autocorrelations or identify the auxiliary index with physical space.
