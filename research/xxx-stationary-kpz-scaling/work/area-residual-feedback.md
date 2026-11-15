# A critical-force corrector and its residual spin feedback

Date: 2026-11-15. Status: exact full-flow positive response estimate and variational corrector, with an explicit remaining feedback condition; not independently reviewed. No numerical computation was performed.

The filtered Yangian residual has a bounded positive response at the cubic time scale under the actual full Ishimori flow, despite its much larger instantaneous norm. An explicit temporal corrector consequently produces an even source of bounded norm whose full force is $O(N^{-3/2})$. Its spin contact is controlled by one remaining mixed residual response. The known static orthogonality does not make that response vanish; an analytic two-sector example demonstrates the possible cancellation.

This separates two issues that the instantaneous force bound combines: reducing the force is possible by an actual time corrector, while preserving the calibrated contact requires a dynamical feedback estimate.

## The actual filtered decomposition

Use the selected skew-adjoint generator $A$, the commuting chiral filter $Q_{\eta_N}^B$, and the notation of [the filtered contact theorem](filtered-area-contact.md). Fix $\eta_N=N^{-\epsilon}$ with $0<\epsilon<1/2$, for example $\epsilon=1/4$. Put

\[
\varepsilon_N=N^{-3/2},\qquad
F_N=Q_{\eta_N}^B Y_N(f),\qquad
s_N=Q_{\eta_N}^B S_N(f),\qquad
r_N=Q_{\eta_N}^B R_N(f).
\tag{1}
\]

The actual Hilbert-space identity is

\[
AF_N=s_N+r_N,
\qquad F_N\in D(A),\qquad
\|F_N\|_2\leq C_f,\qquad \|s_N\|_2\leq C_f\varepsilon_N.
\tag{2}
\]

Here $S_N$ and $R_N$ are the complete linear and residual terms of the Yangian derivative. In particular

\[
\varepsilon_N^{-1}S_N(f)
=2\sqrt3\,\psi(1/N)Z_N(D_Nf).
\]

The existing force theorem supplies $r_N\in L^2$, with the upper bound $\|r_N\|_2\leq C N^{-1}\sqrt{\log(e+N)}$. The contact theorem gives, for each fixed smooth spin packet $Z_N(g)$,

\[
\varepsilon_N^{-1}\langle s_N,Z_N(g)\rangle
\longrightarrow c(f,g):=2\sqrt3\int f'(x)g(x)\,dx,
\qquad
\varepsilon_N^{-1}\langle r_N,Z_N(g)\rangle\longrightarrow0.
\tag{3}
\]

The inversion parity of $F_N$ is even; that of $s_N,r_N$ is odd. These facts are retained below. No projected dynamics is substituted for $A$.

## A full-flow positive residual response

For $z>0$, define

\[
Q_z^A=z(z-A)^{-1},\qquad
\mathcal M_N^{\rm full}(z)
=\operatorname{Re}\langle r_N,(z-A)^{-1}r_N\rangle.
\tag{4}
\]

This is a positive scalar by the skew-adjoint spectral theorem, and

\[
\mathcal M_N^{\rm full}(z)=z^{-1}\|Q_z^A r_N\|_2^2.
\]

Writing $L=-iA$, the multiplier of $Q_z^AA$ has absolute value $z|\omega|/\sqrt{z^2+\omega^2}\leq z$. Apply this bounded multiplier to (2), obtaining

\[
\boxed{
\mathcal M_N^{\rm full}(z)
\leq z^{-1}\left(z\|F_N\|_2+\|s_N\|_2\right)^2.}
\tag{5}
\]

At the cubic frequency $z=\lambda\varepsilon_N$, with fixed $\lambda>0$,

\[
\boxed{\mathcal M_N^{\rm full}(\lambda\varepsilon_N)
\leq C_{f,\lambda}\varepsilon_N.}
\tag{6}
\]

The direct instantaneous norm bound would only give $C N^{-1/2}\log(e+N)$ at this frequency. Equation (6) retains actual temporal cancellation in the full residual. It follows from its exact derivative decomposition, not from a decay assumption.

There is a corresponding time-domain impulse bound, valid for every real $T$:

\[
\int_0^T G_A(t)r_N\,dt
=G_A(T)F_N-F_N-\int_0^T G_A(t)s_N\,dt,
\]

\[
\boxed{
\left\|\int_0^T G_A(t)r_N\,dt\right\|_2
\leq2\|F_N\|_2+|T|\|s_N\|_2.}
\tag{7}
\]

Thus the full residual impulse stays bounded over $T=O(N^{3/2})$. Neither (6) nor (7) says that it vanishes on that scale.

## An explicit source with cubic force

Let

\[
\mathsf q_z=z^2(z^2-A^2)^{-1}
=\frac z2\int_{\mathbb R}e^{-z|t|}G_A(t)\,dt.
\tag{8}
\]

Define the corrected source

\[
\boxed{
H_{N,z}=F_N+A(z^2-A^2)^{-1}r_N
=\mathsf q_zF_N-A(z^2-A^2)^{-1}s_N.}
\tag{9}
\]

The second equality follows from (2) and $A^2(z^2-A^2)^{-1}=\mathsf q_z-I$. All operators in (9) are bounded on the indicated Hilbert vectors. Both terms of its second expression belong to $D(A)$, since $A\mathsf q_z$ and $A^2(z^2-A^2)^{-1}$ are bounded. Hence this is an actual generator-domain source. It also remains even under spin inversion, because $A$ reverses inversion parity and $\mathsf q_z$ preserves it.

The elementary spectral multiplier bounds give

\[
\|A(z^2-A^2)^{-1}\|\leq\frac1{2z},
\qquad \|A\mathsf q_z\|\leq\frac z2,
\qquad \|I-\mathsf q_z\|\leq1.
\]

Consequently

\[
\boxed{
\|H_{N,z}\|_2\leq\|F_N\|_2+\frac{\|s_N\|_2}{2z},
\qquad
\|AH_{N,z}\|_2\leq\frac z2\|F_N\|_2+\|s_N\|_2.}
\tag{10}
\]

At $z=\lambda\varepsilon_N$, (10) proves a bounded source norm and an $O(\varepsilon_N)$ full force. This supplies the missing force order as an upper bound for a corrected observable. It does not give a positive lower bound on this corrected source's norm or contact.

The correction also has an exact variational interpretation. It is the unique minimizer over $H\in D(A)$ of

\[
\mathcal E_{N,z}(H)=\|AH-s_N\|_2^2+z^2\|H-F_N\|_2^2.
\tag{11}
\]

Indeed

\[
AH_{N,z}-s_N=\mathsf q_zr_N,
\qquad H_{N,z}-F_N=A(z^2-A^2)^{-1}r_N.
\tag{12}
\]

For $h\in D(A)$, these two vectors make the cross term in $\mathcal E_{N,z}(H_{N,z}+h)$ vanish by skew-adjointness. The remaining difference is $\|Ah\|_2^2+z^2\|h\|_2^2$, proving uniqueness. Spectral calculus also evaluates the minimum:

\[
\boxed{
\min_H\mathcal E_{N,z}(H)
=\langle r_N,\mathsf q_zr_N\rangle
=z\mathcal M_N^{\rm full}(z).}
\tag{13}
\]

Thus (6) is precisely a bounded critical cost for correcting the residual while penalizing the source change. The norm of that change need not tend to zero.

## The exact contact retained by the correction

Equation (12) gives the contact without differentiating a limiting correlation:

\[
\boxed{
\varepsilon_N^{-1}\langle AH_{N,\lambda\varepsilon_N},Z_N(g)\rangle
=\varepsilon_N^{-1}\langle s_N,Z_N(g)\rangle
+\mathfrak b_N(\lambda;f,g),}
\tag{14}
\]

\[
\mathfrak b_N(\lambda;f,g)
:=\varepsilon_N^{-1}
\langle\mathsf q_{\lambda\varepsilon_N}r_N,Z_N(g)\rangle.
\tag{15}
\]

This is the mixed feedback of the actual residual into the physical spin after symmetric time averaging on the critical horizon. It is bounded uniformly in $N$: from (2),

\[
\|\mathsf q_zr_N\|_2
\leq\frac z2\|F_N\|_2+\|s_N\|_2,
\tag{16}
\]

and the packet norm is uniformly bounded. The static orthogonality in (3) instead controls the same pairing with $\mathsf q_z$ replaced by the identity. Those are different statements.

A sufficient remaining condition is

\[
\mathfrak b_N(\lambda;f,g)\longrightarrow0.
\tag{17}
\]

More weakly, for profiles with $c(f,g)\ne0$, it suffices to establish

\[
\liminf_{N\to\infty}
|c(f,g)+\mathfrak b_N(\lambda;f,g)|>0.
\tag{18}
\]

Combined with (10), (14), and the exact positive deficit inequality from [the contact theorem](filtered-area-contact.md), condition (18) would give an order-one lower bound on the spin deficit at $z=\lambda N^{-3/2}$. This would establish nontrivial critical spin response for those packets, not the full KPZ profile.

The feedback in (15) uses the full flow. In a Feshbach or Mori formula, propagation inside the complement of a spin/source subspace is a different evolution. Neither (6) nor (13) supplies its projected-memory bound. In particular, the cancellation responsible for (6) includes returns through the explicit spin source $s_N$; discarding those returns changes the estimate's object.

## Why the present bounds do not preserve contact automatically

The following finite-dimensional spectral example is a counterexample only to such an automatic inference. Let $e,o,o_0$ be orthonormal real vectors, with inversion fixing $e$ and negating $o,o_0$. Set

\[
Ae=d_N o,\qquad Ao=-d_N e,\qquad Ao_0=0,
\qquad d_N=N^{-1},\qquad \varepsilon_N=N^{-3/2}.
\]

Define

\[
F_N=e,\qquad
Z_N=\frac{\varepsilon_N}{d_N}o
+\sqrt{1-\frac{\varepsilon_N^2}{d_N^2}}\,o_0,
\qquad
s_N=\varepsilon_N Z_N,
\qquad r_N=AF_N-s_N.
\tag{19}
\]

Then $\|F_N\|=\|Z_N\|=1$, $\|s_N\|=\varepsilon_N$, $\|AF_N\|=d_N$, and

\[
\langle AF_N,Z_N\rangle=\varepsilon_N,
\qquad\langle r_N,Z_N\rangle=0.
\tag{20}
\]

Thus it has nonzero cubic contact and exact static residual orthogonality, as well as the same parity and a force upper bound consistent with (2). The full-flow response bound (5) holds automatically. Nevertheless at $z=\lambda\varepsilon_N$ the corrected source in (9) is

\[
H_{N,z}=\frac{z^2+\varepsilon_N^2}{z^2+d_N^2}\,e,
\]

\[
\varepsilon_N^{-1}\langle AH_{N,z},Z_N\rangle
=\frac{z^2+\varepsilon_N^2}{z^2+d_N^2}\longrightarrow0,
\qquad
\mathfrak b_N(\lambda)\longrightarrow-1.
\tag{21}
\]

The correction removes the high-frequency sector carrying the small contact and leaves the mostly invariant spin sector. This example is not a model of the selected spin chain and does not contradict its conjectured scaling. It proves that the static contact, weak residual orthogonality, full-flow positive bound, and critical-force correction together still do not imply (17) or (18).

The new actual estimate is the critical full-flow residual response (6), and the constructive improvement is the bounded source with critical force (9)–(10). The next useful dynamical target is the mixed feedback (15), or a source-specific complement estimate that prevents its cancellation of $c(f,g)$.
