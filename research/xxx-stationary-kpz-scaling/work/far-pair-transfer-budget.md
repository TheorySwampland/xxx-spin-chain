# A positive spectral budget for macroscopic pair transfer

Date: 2026-11-15. Status: exact selected-flow projection and positive frequency-integrated bound; not independently reviewed. No numerical computation was performed.

The unknown far-pair area response is represented by an actual square-integrable two-site transfer kernel. Its entire separation dependence has a positive budget controlled by the slope of the physical spin resolvent. Integrating over the critical Laplace parameter gives a uniform finite bound independent of the unknown two-point profile. This constrains the family of macroscopic nonlinear responses more sharply than a pointwise source norm bound, but does not prove their cancellation or a nonzero critical spin deficit.

Reflection also constrains the kernel. Exact antisymmetry holds before chiral filtering; the actual one-sided chiral filter inherits it asymptotically in the source-preserving window. Reflection reverses the chiral flow, so it cannot be commuted through that one-sided filter exactly.

## Actual response and spin spectral band

Use the selected commuting skew-adjoint generators $A,B$, the vector inner product $\langle F,H\rangle=\mathbb E[F\cdot H]/3$, and

\[
\varepsilon_N=N^{-3/2},\qquad z=\lambda\varepsilon_N,\qquad
q_z=z^2(z^2-A^2)^{-1},\qquad Q_\eta=\eta(\eta-B)^{-1}.
\tag{1}
\]

Let $Z=Z_N(g)=\sqrt{3/N}\sum_jg(j/N)n_j$ for real smooth compactly supported $g$. For a real finite-support antisymmetric kernel $K$, put

\[
Y_N[K]=-{6\over N}\sum_{i<j}K_{ij}n_i\times n_j,
\]

\[
D_N(\lambda;K,g)
=\varepsilon_N^{-1}\langle A q_zQ_\eta Y_N[K],Z\rangle.
\tag{2}
\]

The operator $Aq_z$ is bounded with norm at most $z/2$, so (2) exists without putting the unfiltered area in $D(A)$. For the actual far-pair source it equals the nonlinear term retained in [the macroscopic feedback decomposition](mesoscopic-area-feedback.md).

Define the even vector

\[
v_{N,\lambda,g}
=-\varepsilon_N^{-1}Q_\eta^*Aq_zZ.
\tag{3}
\]

Then $D_N=\langle Y_N[K],v_{N,\lambda,g}\rangle$. Let

\[
r_{N,\eta}(\lambda;g)
=\langle Q_\eta^*Z,q_{\lambda\varepsilon_N}Q_\eta^*Z\rangle.
\tag{4}
\]

Joint spectral calculus for $A,B$, and differentiation of the bounded rational multiplier, give the exact identity

\[
\boxed{
\|v_{N,\lambda,g}\|_2^2
=\lambda^2\langle Q_\eta^*Z,q_z(I-q_z)Q_\eta^*Z\rangle
=\frac{\lambda^3}{2}\partial_\lambda r_{N,\eta}(\lambda;g).}
\tag{5}
\]

For example, at scaled physical frequency $\xi=\omega_A/\varepsilon_N$, the squared multiplier in (3) is $\xi^2\lambda^4/(\lambda^2+\xi^2)^2$. It equals $\lambda^3/2$ times the derivative of $\lambda^2/(\lambda^2+\xi^2)$. Differentiation is justified on every compact positive $\lambda$ interval by the uniform bound on this derivative.

Since the chiral multiplier has modulus at most one and commutes with $A$, (5) also implies

\[
\|v_{N,\lambda,g}\|_2^2
\leq\frac{\lambda^3}{2}\partial_\lambda
\langle Z,q_{\lambda\varepsilon_N}Z\rangle
\leq\frac{\lambda^2}{4}\|Z\|_2^2.
\tag{6}
\]

Thus the far-pair transfer probes the spin spectrum near the selected frequency, rather than the whole low-frequency response. The first inequality is stronger than the final pointwise norm bound whenever that positive response has a small slope.

## The complete two-site vector projection

For $i<j$, define

\[
e_{ij}={3\over\sqrt2}\,n_i\times n_j.
\tag{7}
\]

These vector observables form an orthonormal family. Each norm is one because $\mathbb E|n_i\times n_j|^2=2/3$; different unordered pairs are orthogonal by fresh-spin centering. They span the rotation-covariant vector sector that is linear in each of two distinct spins. The uniqueness of the cross product as the spin-one component of two spin-one coordinates identifies this entire multilinear two-site sector, not just a selected orientation.

Set

\[
c_{N,ij}(\lambda;g)=\langle e_{ij},v_{N,\lambda,g}\rangle.
\]

Bessel's inequality and (5) give

\[
\boxed{
\sum_{i<j}|c_{N,ij}(\lambda;g)|^2
\leq\frac{\lambda^3}{2}\partial_\lambda r_{N,\eta}(\lambda;g).}
\tag{8}
\]

This sum retains every separation and all pair positions. There is no independence assertion about the evolved spin; its entire actual two-site projection is on the left.

Represent it as a kernel on the ordered plane. On the cell $[i/N,(i+1)/N)\times[j/N,(j+1)/N)$ with $i<j$, put

\[
h_N(\lambda,g;x,y)=N c_{N,ij}(\lambda;g),
\tag{9}
\]

and put zero in the remaining part of $x<y$. Then

\[
\|h_N(\lambda,g)\|_{L^2(x<y)}^2
=\sum_{i<j}|c_{N,ij}(\lambda;g)|^2.
\]

If $K_N(x,y)=K_{ij}$ on the same cells, the response (2) is exactly

\[
\boxed{
D_N(\lambda;K,g)
=-2\sqrt2\int_{x<y}K_N(x,y)h_N(\lambda,g;x,y)\,dx\,dy.}
\tag{10}
\]

For a fixed smooth macroscopic kernel supported away from the diagonal, its sampled $K_N$ converges in $L^2$ to that kernel. Equations (6), (8), and (10) make the replacement error tend to zero uniformly on compact $\lambda$ intervals. Thus the actual far-pair observable is a continuous linear functional of one controlled two-variable kernel, with no singular diagonal distribution hidden in this pairing.

## An integrated positive budget

The function $r_{N,\eta}(\lambda;g)$ is increasing. As $\lambda\to\infty$ it tends to $\|Q_\eta^*Z\|_2^2$, while as $\lambda\downarrow0$ it tends to $\|P_{\ker A}Q_\eta^*Z\|_2^2$. Integrating (5) and (8) therefore proves

\[
\boxed{
\int_0^\infty
\frac{\|h_N(\lambda,g)\|_{L^2(x<y)}^2}{\lambda^3}\,d\lambda
\leq\frac12\left[
\|Q_\eta^*Z\|_2^2-\|P_{\ker A}Q_\eta^*Z\|_2^2\right]
\leq\frac12\|Z\|_2^2.}
\tag{11}
\]

Likewise, applying Cauchy–Schwarz directly to (2) gives

\[
\boxed{
\int_0^\infty\frac{|D_N(\lambda;K,g)|^2}{\lambda^3}\,d\lambda
\leq\frac12\|Y_N[K]\|_2^2\|Z\|_2^2.}
\tag{12}
\]

All these quantities refer to the actual selected dynamics. The proof neither assumes a limiting profile nor replaces the complementary evolution by a closed source dynamics.

For a fixed packet $g$, (11) supplies weak subsequential compactness of the full transfer kernel in the Hilbert space with measure $\lambda^{-3}d\lambda\,dx\,dy$ on $(0,\infty)\times\{x<y\}$. It controls simultaneous tests in frequency and separation. It does not identify the weak limit or by itself establish pointwise convergence in $\lambda$.

## Reflection and the chiral-filter distinction

First omit $Q_\eta$ in (2). Lattice reflection commutes with $A$ and sends $e_{ij}$ to $-e_{-j,-i}$. Therefore its unfiltered coefficients obey the exact identity

\[
c_{N,ij}^{\,0}(\lambda;g)
=-c_{N,-j,-i}^{\,0}(\lambda;g^{\rm ref}),
\qquad g^{\rm ref}(x)=g(-x).
\tag{13}
\]

For the translation-covariant area family

\[
K_{ij}^{f}=\frac{f(i/N)+f(j/N)}2\psi((j-i)/N),\quad i<j,
\]

with real even $\psi$, translation covariance makes the unfiltered bilinear response a real convolution form in the sampled profiles. Reflection makes its convolution kernel odd. Consequently, for real finite sampled profiles,

\[
\boxed{D_N^0(\lambda;f,g)=-D_N^0(\lambda;g,f),
\qquad D_N^0(\lambda;f,f)=0.}
\tag{14}
\]

The same statement holds after an even separation cutoff selecting the far-pair portion.

Reflection reverses $B$, and hence sends $Q_\eta$ to $Q_\eta^*$. Equation (14) is therefore not asserted as an exact identity for the actual one-sided-filtered source. In the source-preserving window, however,

\[
|D_N(\lambda;f,g)-D_N^0(\lambda;f,g)|
\leq\frac\lambda2\|(Q_\eta-I)Y_N(f)\|_2\|Z_N(g)\|_2
\longrightarrow0.
\tag{15}
\]

This follows from the bounded $Aq_z/\varepsilon_N$ multiplier and the established chiral source modulus, and holds uniformly for $\lambda$ in compact intervals. Thus the physical one-sided-filtered response inherits the antisymmetry asymptotically. No time-frame rotation has been removed by a symmetry assertion.

## What remains unconstrained

The common chiral Euler law transports both legs of the pair and the spin detector together. At the level of a limiting two-site kernel this fixes their total momentum, while leaving the relative separation coordinate in (9) free. Global total-spin conservation supplies the outgoing zero-momentum cancellation but does not eliminate a sum over one incoming leg: that insertion is the nonzero collective source $M\times n_j$ on a finite volume.

The positive budget (11) constrains the retained far-pair transfer across frequency and separation, and (14) fixes its spatial antisymmetry. Neither implies that $h_N$ tends to zero. A nonzero macroscopic kernel is compatible with all these bounds, and its norm can consume a finite part of the physical spin's spectral-band response. An independent estimate on this actual kernel, or on its source-specific sign and feedback, is still required to control the critical spin profile.
