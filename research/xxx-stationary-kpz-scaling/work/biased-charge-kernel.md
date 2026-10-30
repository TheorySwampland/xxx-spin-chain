# Charge control in a weakly polarized product state

Date: 2026-10-29. Status: analytic estimate, not independently reviewed. No numerical computation was performed.

The auxiliary Jacobi matrix has a stronger gap than the earlier resistance-sum estimate: a weighted Hardy inequality gives \(\lambda_{\min}(M_{aa}(0))\geq a^2/4\). Together with the uniform operator-norm bound on exact-span densities, this proves biased Hilbert-space admissibility in a fixed window \(a|h|\leq1/8\). The window scales with \(a|h|\), rather than the earlier sufficient \(a^3|h|\).

The mixed-spin biased Gram operator is not identified by this result. Its uniform off-diagonal control remains distinct from density admissibility and from the exact current-contact calculation below.

## A sharper auxiliary Hardy gap

Use the ground-state transform from [charge locality](charge-locality-rate.md):

\[
g_j=\frac{\sqrt{2j+1}}{j(j+1)},\qquad
\mu_j=g_j^2=\frac1{j^2}-\frac1{(j+1)^2},
\qquad j=1,\ldots,N,\quad N=2a-1,
\]

\[
\langle gf,M_{aa}(0)\,gf\rangle
=c_0|f_1|^2+
\sum_{j=1}^{N-1}c_j|f_{j+1}-f_j|^2,
\]

\[
c_0=a^2-\frac14,\qquad
c_j=\frac{4a^2-(j+1)^2}{4(j+1)}.
\tag{1}
\]

Set \(f_0=0\), \(R_k=\sum_{i=0}^{k-1}c_i^{-1}\), and
\(M_k=\sum_{j=k}^N\mu_j=1/k^2-1/(4a^2)\).
The relevant Hardy constant is

\[
B=\max_{1\leq k\leq N}R_kM_k.
\]

In fact,

\[
\boxed{B=\frac1{a^2}.}
\tag{2}
\]

To prove this, put \(A=2a\). For \(k\geq1\),

\[
R_k=\frac4{A^2-1}
+\sum_{m=2}^k\frac{4m}{A^2-m^2}
\leq
\frac4{A^2-1}
+\frac{2k(k+1)-4}{A^2-k^2}.
\]

Multiplication by \(M_k=(A^2-k^2)/(A^2k^2)\) gives

\[
R_kM_k
\leq
\frac{2k(k+1)-4(k^2-1)/(A^2-1)}{A^2k^2}
\leq\frac4{A^2}.
\]

At \(k=1\), equality is exact, proving (2).

For completeness, the finite weighted Hardy inequality used here is

\[
\sum_{j=1}^N\mu_j|f_j|^2
\leq4B\sum_{i=0}^{N-1}c_i|f_{i+1}-f_i|^2.
\tag{3}
\]

A short proof avoids an external norm theorem. Weighted Cauchy–Schwarz and
\(\sum_{i<j}(R_{i+1}-R_i)/\sqrt{R_{i+1}}\leq2\sqrt{R_j}\)
give

\[
|f_j|^2\leq
2\sqrt{R_j}\sum_{i<j}
c_i|f_{i+1}-f_i|^2\sqrt{R_{i+1}}.
\]

Summation by parts, using \(M_j\leq B/R_j\), gives

\[
\sum_{j\geq k}\mu_j\sqrt{R_j}
\leq\frac{2B}{\sqrt{R_k}}.
\]

Summing the preceding Cauchy–Schwarz bound and exchanging its finite sums proves (3).

Combining (1)–(3),

\[
\boxed{\lambda_{\min}(M_{aa}(0))\geq\frac{a^2}{4}.}
\tag{4}
\]

This is a lower bound, not the exact eigenvalue. On the selected ray \(\lambda=a\), the density transfer therefore satisfies

\[
\frac12I\leq\mathbb T_a=I-\frac{M_{aa}(0)}{4a^4}
\leq\left(1-\frac1{16a^2}\right)I.
\tag{5}
\]

The lower inequality uses the already proved upper edge \(M_{aa}(0)<2a^4I\).

## Natural-window biased density convergence

Let \(Q_a=aX_{a-1/2}(a)\), with reflection-odd exact-span densities \(q_{a,r}\). The [operator-density bound](operator-density-bound.md) and (5) give

\[
\|q_{a,r}\|_{\rm op}\leq1+\frac1{2a}\leq\frac32,\qquad
\|q_{a,r}\|_{2,\tau}
\leq\frac1{\sqrt{12}\,a}
\exp\left[-\frac{r-2}{32a^2}\right].
\tag{6}
\]

In the polarized product state
\(\omega_h=\bigotimes_x e^{h\sigma_x^z}/(2\cosh h)\),
write \(m=\tanh h\). On an interval of \(r\) sites its density relative to normalized trace is
\(D_m=\prod_x(1+m\sigma_x^z)\), and

\[
\|D_m\|_{2,\tau}=(1+m^2)^{r/2}.
\]

Hölder's inequality, followed by
\(\|q^2\|_{2,\tau}\leq\|q\|_{\rm op}\|q\|_{2,\tau}\)
for Hermitian \(q\), yields

\[
\begin{aligned}
\|q_{a,r}\|_{2,\omega_h}^2
&\leq(1+m^2)^{r/2}
\|q_{a,r}\|_{\rm op}\|q_{a,r}\|_{2,\tau}\\
&\leq
\frac{\sqrt3}{4a}
\exp\left[
\frac r2\log(1+m^2)-\frac{r-2}{32a^2}
\right].
\end{aligned}
\tag{7}
\]

This replaces the linear-in-\(|h|\) exponential penalty in the earlier operator-density comparison by a quadratic one. In particular, if \(a|h|\leq1/8\), then \(m^2\leq1/(64a^2)\), so

\[
\boxed{
\|q_{a,r}\|_{2,\omega_h}
\leq
\frac{3^{1/4}e^{1/32}}{2\sqrt a}\,
e^{-r/(128a^2)}.
}
\tag{8}
\]

The numerical constants have been rounded upward; no sharp crossover coefficient is claimed.

Reflection oddness gives \(\omega_h(q_{a,r})=0\). Product-state clustering bounds the susceptibility norm of a range-\(r\) density by
\(\sqrt{2r-1}\,\|q_{a,r}\|_{2,\omega_h}\).
Therefore (8) is summable with every polynomial range weight. The density and its continuity-current series converge in the biased susceptibility and graph norms.

For the current series, endpoint creation/removal can be written as a fixed boundary commutator followed by a conditional expectation and translation. These operations have a fixed operator-norm cost, and their tracial Hilbert–Schmidt norm is bounded by the endpoint isometry. Thus the same Hölder estimate applies, with fixed factors and a one-site range shift. Commutation adds only a polynomial factor in the support length; each local Hamiltonian term commutes with the local product Gibbs weight for the conserved magnetization.

The coefficientwise continuity identity consequently passes to these convergent series. It gives a conserved susceptibility-space vector in \(\omega_h\), with the same extensive charge, throughout \(a|h|\leq1/8\). This is the admissibility needed for a finite-family Mazur bound. It does not assume a complete hydrodynamic charge basis.

## Auxiliary thermal channel

Let \(S^\alpha\) act in the spin-\(s\) auxiliary space, \(a=s+1/2\), and put

\[
A=\boldsymbol\sigma\cdot\boldsymbol S+\frac12,\qquad
d=\lambda^2+a^2,\qquad
U_\lambda=\frac{A+i\lambda}{\sqrt d}.
\tag{9}
\]

Since \(A^2=a^2I\), this is exactly the unitary Lax normalization used in the operator-density note. Both \(U_\lambda\) and the product state
\(\rho_p(h)\otimes\rho_s(h)\), where

\[
\rho_p(h)=\frac{e^{h\sigma^z}}{2\cosh h},\qquad
\rho_s(h)=\frac{e^{2hS^z}}{\chi_s(h)},\qquad
\chi_s(h)=\frac{\sinh(2ah)}{\sinh h},
\]

commute with total magnetization; the unitary therefore preserves this joint state.

The auxiliary Heisenberg channel is

\[
\mathcal E_h(X)
=\operatorname{Tr}_p\!\left[
(\rho_p(h)\otimes I)U_\lambda^\dagger(I\otimes X)U_\lambda
\right].
\]

Pauli multiplication gives

\[
\boxed{
\mathcal E_h
=I+\frac1d\left[\mathcal G_h+i\lambda m[S^z,\cdot]\right],
}
\tag{10}
\]

\[
\mathcal G_h
=\mathcal D_{S^z}
+\frac{1+m}{2}\mathcal D_{S^+}
+\frac{1-m}{2}\mathcal D_{S^-},\qquad
\mathcal D_L(X)=L^\dagger XL-\frac12\{L^\dagger L,X\}.
\]

The diagonal subalgebra \(X=f(S^z)\) is invariant; the skew term vanishes there. On auxiliary weights \(u=-s,\ldots,s\),

\[
\begin{aligned}
(\mathcal G_hf)(u)
={}&\frac{1+m}{2}[s(s+1)-u(u+1)]\,[f(u+1)-f(u)]\\
&+\frac{1-m}{2}[s(s+1)-u(u-1)]\,[f(u-1)-f(u)].
\end{aligned}
\tag{11}
\]

This is a reversible birth-death generator with stationary weights proportional to \(e^{2hu}\). At zero field, its nonzero eigenvalues in absolute value start at one: \(\mathcal G_0\) is minus one half of the adjoint SU(2) Casimir.

Comparing the edge rates to their zero-field values costs a factor \(1-|m|\), while the ratio of the largest and smallest Gibbs weights is \(e^{4|h|s}\). Comparing Dirichlet forms and centered variances therefore gives the gap estimate

\[
\boxed{
\operatorname{gap}(-\mathcal G_h)
\geq g_h:=(1-|m|)e^{-4|h|s}.
}
\tag{12}
\]

Thus on centered diagonal auxiliary observables,

\[
\|(I-\mathcal E_h)^{-1}\|
\leq\frac{d}{g_h}.
\tag{13}
\]

This is uniform on \(a|h|\leq c\) after the explicit \(d\) factor. It concerns the two-auxiliary thermal channel, not the full mixed-charge Gram transfer.

## Uniform diagonal Gram bound

The unitary interval identity makes (13) useful without estimating every physical range separately. Define

\[
Y_R=\frac1d\sum_{i=1}^R
U_{i+1:R}^\dagger
(\boldsymbol\sigma_i\cdot\boldsymbol S)
U_{i+1:R}.
\tag{14}
\]

The exact interval-projected charge is
\(F_R=(2s+1)^{-1}\operatorname{Tr}_{\rm aux}Y_R\).
This is equation (9) of [the operator-density note](operator-density-bound.md), including its scalar centering.

Evaluate \(Y_R\) in the stationary enlarged product state
\(\omega_h\otimes\rho_s(h)\). Put

\[
\mu_s=\operatorname{Tr}(\rho_sS^z),\qquad
Z=S^z-\mu_s I.
\]

Every summand has mean \(m\mu_s/d\). For two summands separated by \(r\geq1\), their connected covariance is exactly

\[
\boxed{
\frac{m^2}{d^2}
\langle\mathcal E_h^{\,r-1}Z,Z\rangle_{\rho_s}.
}
\tag{15}
\]

To see this, cancel the common unitary suffix using invariance of the enlarged state. Averaging the earlier physical spin replaces its \(\boldsymbol\sigma\cdot\boldsymbol S\) by \(mS^z\). The intermediate sites give \(\mathcal E_h^{r-1}\). At the later site, \(\boldsymbol\sigma\cdot\boldsymbol S\) commutes with its own unitary Lax matrix; stationarity removes that unitary, and physical averaging supplies the second factor \(mS^z\).

The same-site variance is

\[
\frac{s(s+1)-m\mu_s-m^2\mu_s^2}{d^2},
\tag{16}
\]

because \((\boldsymbol\sigma\cdot\boldsymbol S)^2
=s(s+1)I-\boldsymbol\sigma\cdot\boldsymbol S\).

On \(\lambda=a\), the diagonal channel \(\mathcal E_h\) is a reversible stochastic matrix with nonnegative spectrum. Its one-step exit probability is
\([s(s+1)-u^2-mu]/(2a^2)\leq1/2\).
Using (13), summing (15), and dropping the finite-interval factors \(1-r/R\leq1\), one obtains

\[
\frac1R\operatorname{Var}_{\omega_h\otimes\rho_s}(Y_R)
\leq
\frac{s(s+1)+2m^2d\,\operatorname{Var}_{\rho_s}(S^z)/g_h}{d^2}.
\tag{17}
\]

Here \(m\mu_s\geq0\) was used to bound (16). The estimate holds uniformly in \(R\).

Let the superscript “odd” denote reflection-odd projection on the physical interval. Normalized auxiliary partial trace is completely positive and unital, so Jensen's inequality gives

\[
\|F_R^{\rm odd}\|_{2,\omega_h}^2
\leq\|Y_R^{\rm odd}\|_{2,\omega_h\otimes\tau_s}^2
\leq e^{4|h|s}
\|Y_R^{\rm odd}\|_{2,\omega_h\otimes\rho_s}^2.
\]

The last inequality uses \(\tau_s\leq e^{4|h|s}\rho_s\). Reflection is an orthogonal projection in this product-state norm and annihilates scalar means, so its last norm is bounded by the variance in (17).

The biased density convergence above identifies the intensive interval variance with the susceptibility Gram as \(R\to\infty\), for each fixed admissible \(a,h\). Since \(\operatorname{Var}_{\rho_s}S^z\leq s^2\leq a^2\), the scaled reflection-odd charge satisfies

\[
\boxed{
C_{aa}^{\rm odd}(h)
\leq e^{4|h|s}
\left[
\frac{a^2-1/4}{4a^2}
+\frac{(am)^2e^{4|h|s}}{1-|m|}
\right].
}
\tag{18}
\]

In particular, for \(a|h|\leq c\leq1/8\),

\[
C_{aa}^{\rm odd}(h)
\leq e^{4c}\left[
\frac14+\frac{c^2e^{4c}}{1-\tanh c}
\right].
\tag{19}
\]

This is a uniform diagonal Gram bound at the natural auxiliary cutoff. It is derived from the finite unitary MPO and auxiliary Gibbs channel, without a hydrodynamic Drude completeness assumption.

## Exact all-spin current contact

The finite-MPO current overlap can also be evaluated for every auxiliary spin. Define

\[
P_s(h)=\operatorname{Tr}\rho_s(h)^2
=\frac{\chi_s(2h)}{\chi_s(h)^2}
=\tanh h\,\coth(2ah).
\]

Then, in the normalization of the conserved-charge note,

\[
\boxed{
g_{X_s(\lambda)}(h)
=\frac{a\lambda}{2(\lambda^2+a^2)^2}\,
\frac{dP_s(h)}{dh}.
}
\tag{20}
\]

The apparent singularity at \(h=0\) is removable. The formula is derived below from a finite auxiliary channel; it is not an extrapolation of the small-spin examples in [Medenjak, Karrasch and Prosen, equations (67)–(72)](https://arxiv.org/pdf/1702.04677).

For the algebra, it is convenient to use
\(V_\lambda=(\lambda+iA)/\sqrt d=iU_{-\lambda}\).
Changing the spectral variable in identically ordered monodromies shows that its centered logarithmic-derivative charge is
\(X_V(\lambda)=-X_U(-\lambda)\).
In the standard \(S^z\) basis, \(A\) is real, so
\(X_U(-\lambda)=X_U(\lambda)^*\).
The physical current has \(j^*=-j\), while \(\omega_h\) is real. Its overlap with a Hermitian magnetization-neutral charge is real. Therefore
\(g_{X_U(-\lambda)}=-g_{X_U(\lambda)}\), and the overlap computed in the \(V\) convention equals the one in (20). Scalar normalization terms have zero current overlap.

Introduce the Schrödinger transfer and two-site current insertion

\[
E_{\lambda,\mu}(X)
=\operatorname{Tr}_p
\left[V_\lambda^\dagger(\rho_p\otimes X)V_\mu\right],
\]

\[
C_{\lambda,\mu}(X)
=\operatorname{Tr}_{12}
\left[
(V_{\lambda,1}V_{\lambda,2})^\dagger
(\rho_p\otimes\rho_p\,j_{12}\otimes X)
V_{\mu,1}V_{\mu,2}
\right].
\tag{21}
\]

Write \(E=E_{\lambda,\lambda}\), \(C=C_{\lambda,\lambda}\), and let a prime mean a derivative in \(\mu\) at \(\mu=\lambda\). The right fixed state of \(E\) is \(\rho_s\), and the left fixed functional is \(\ell(X)=\operatorname{Tr}X\). The channel is primitive for fixed finite \(s,h,\lambda\): its Kraus span contains \(S^\pm\) and the identity, so the fixed commutant is scalar and there is no nontrivial peripheral phase. Thus the required differentiated finite-MPO limits follow from finite-dimensional spectral perturbation with an exponentially decaying remainder.

Unitarity gives \(\ell C=0\). Since
\(V_\lambda'V_\lambda^\dagger=-iA/d\), the centered left derivative source is

\[
B(X)=\ell E'(X)-\ell E'(\rho_s)\ell(X)
=-\frac{im}{d}\operatorname{Tr}(ZX).
\tag{22}
\]

Differentiating the current insertion in the long product of transfer matrices therefore yields

\[
g_X=-i\left[
\ell C'(\rho_s)
+B(I-E)^{-1}C(\rho_s)
\right].
\tag{23}
\]

The inverse is on the trace-zero subspace. Derivatives of the right stationary vector and scalar normalization do not contribute because \(\ell C=0\).

The useful all-spin cancellation is

\[
\boxed{
C(\rho_s)
=\frac{\lambda}{d^2}\rho_s
\big[m(s(s+1)-(S^z)^2)-S^z\big]
=\frac{\lambda}{d}(E-I)(\rho_sS^z).
}
\tag{24}
\]

It can be verified directly with ladder operators. For clarity, define
\(F_+(X)=\sum_q(V_\lambda)_{\uparrow q}^\dagger X
(V_\lambda)_{\downarrow q}\), and \(F_-\) with the two rows exchanged. Their explicit forms are

\[
dF_+(X)=
i\lambda(XS^+-S^+X)
(S^z+\tfrac12)XS^+
+S^+X(\tfrac12-S^z),
\]

\[
dF_-(X)=
i\lambda(XS^--S^-X)
+S^-X(S^z+\tfrac12)
+(\tfrac12-S^z)XS^-.
\]

Use \(S^\pm\rho_s=e^{\mp2h}\rho_sS^\pm\),
\(S^-S^+=s(s+1)-(S^z)^2-S^z\), and
\(S^+S^-=s(s+1)-(S^z)^2+S^z\).
Substitution into
\(C=(i/2)p_+p_-(F_-F_+-F_+F_-)\), with
\(p_\pm=(1\pm m)/2\), gives the first equality in (24).
The second is exactly the diagonal birth-death identity (11), transferred to its stationary-weight representation.

Equation (24) removes the inverse in (23):

\[
B(I-E)^{-1}C(\rho_s)
=\frac{im\lambda}{d^2}
\operatorname{Var}_{\rho_s}(S^z).
\]

The direct insertion derivative is

\[
\ell C'(\rho_s)
=\frac{i\lambda(1-m^2)}{2d^2}\mu_s.
\tag{25}
\]

One way to obtain (25) is to write the derivative of
\(V_{\mu,1}V_{\mu,2}\) as the sum of its two local generators. The first generator has zero current trace. For the second,
\(\operatorname{Tr}_2(j_{12}\sigma_2^\alpha)
=\tfrac12\sum_\beta\epsilon_{z\beta\alpha}\sigma_1^\beta\).
In the remaining \(V_1S^\alpha V_1^\dagger\), the terms quadratic in \(A_1\) and the scalar \(\lambda^2\) term cancel under this antisymmetric contraction. The commutator term supplies (25).

Consequently,

\[
g_X
=\frac{\lambda}{2d^2}
\left[(1-m^2)\mu_s
+2m\,\operatorname{Var}_{\rho_s}(S^z)\right].
\]

Finally,

\[
\mu_s=a\coth(2ah)-\frac12\coth h,\qquad
\mu_s'=2\operatorname{Var}_{\rho_s}(S^z),
\qquad m\mu_s=aP_s(h)-\frac12.
\]

Differentiating the last identity proves (20).

## Natural contact crossover

For \(Q_a=aX_{a-1/2}(a)\), (20) simplifies to

\[
\boxed{
g_{Q_a}(h)=\frac1{8a}
\left[
\operatorname{sech}^2h\,\coth(2ah)
-2a\tanh h\,\operatorname{csch}^2(2ah)
\right].
}
\tag{26}
\]

Reflection-odd projection preserves this overlap. For \(h>0\), it is positive. If \(a|h|\leq c\leq1/8\), comparison of auxiliary Gibbs variances to their zero-field value gives
\(\operatorname{Var}_{\rho_s}S^z\geq e^{-4c}s(s+1)/3\)
and hence
\(\mu_s(h)\geq2he^{-4c}s(s+1)/3\).
Keeping only the first positive term in the preceding expression for \(g_X\) proves

\[
\boxed{
|g_{Q_a}(h)|
\geq\frac{e^{-4c}\operatorname{sech}^2c}{16}|h|.
}
\tag{27}
\]

This is uniform in the admitted auxiliary spins.

The exact expression also exhibits the giant cutoff. If \(a\to\infty\) with \(ah=\xi>0\) fixed, then

\[
\frac{g_{Q_a}(h)}h
\longrightarrow
\frac{\coth(2\xi)-2\xi\operatorname{csch}^2(2\xi)}
{8\xi}.
\tag{28}
\]

This tends to \(1/6\) as \(\xi\downarrow0\), and to \(1/(8\xi)\) as \(\xi\to\infty\). Thus the contact changes from order \(h\) to order \(1/a\) on the scale \(a|h|\sim1\). This is an exact static current-contact crossover, not a statement about a dynamical screening time.

## Remaining mixed-spin estimate

The natural-window result proves that all charges with \(a\leq1/(8|h|)\) can be admitted simultaneously when a finite family is chosen. It does not establish a uniform operator comparison between their biased and tracial Gram matrices.

There is a concrete obstruction to obtaining the biased kernel by merely replacing tracial multiplicities in the zero-field Racah answer by SU(2) characters. Already for auxiliary spin \(1/2\), the explicitly evaluated finite-field kernel is

\[
C_{1,1}(h;\lambda,\mu)
=\frac{(1-m^2)
\left[3+m^2\bigl(3+2(\lambda-\mu)^2+2\lambda\mu\bigr)\right]}
{4(1+\lambda^2)(1+\mu^2)\left[1+(\lambda-\mu)^2\right]},
\tag{29}
\]

in the charge normalization used here; see [equation (64) of the finite-field MPO calculation](https://arxiv.org/pdf/1702.04677). After removing the two normalization factors, the term \(m^2\lambda\mu\) still depends on the individual rapidities, not just their difference. At zero field the mixed kernel depends only on that difference. A replacement that only reweights the fused-spin channels of the zero-field difference kernel cannot produce (29). The field-induced one-probe memory terms must also be retained.

For a sparse dyadic family, a sufficient next estimate would be

\[
|C_{ab}(h)|
\leq C\left(\frac ab+h^2ab\right),
\qquad b\geq2a,\quad b|h|\leq c.
\tag{30}
\]

The second term would then be bounded by \(c^2a/b\), giving uniformly bounded dyadic row sums. Proving (9), or a comparable full Gram bound, is still required to carry the complete zero-field logarithmic capacity to the physical auxiliary cutoff. Individual norm control alone does not imply it.

The exact contact formula and diagonal bound do not prove (30): Cauchy–Schwarz only gives a constant bound on each mixed entry, which can cost the square of the number of selected charges. The fused auxiliary \(R\)-matrix and its Gibbs-invariant train relations are a plausible way to separate the difference-kernel contribution from the new memory term, but that mixed-channel identity has not been derived here.

The results above establish the natural admissibility window, an exact all-spin field contact, and a uniform diagonal Gram bound. They do not yet extend the full logarithmic static capacity to \(a\) of order \(1/|h|\), and they leave the original zero-field KPZ profile unresolved.
