# Abel transport bound from bilocal spin charges

Date: 2026-10-29. Status: analytical derivation, not independently reviewed. The Hamiltonian and full tracial state are exactly those in [the input](../input/98-xxx-stationary-kpz-scaling.md). No numerical computation is used. The result below is a nonzero low-frequency current bound, not a superdiffusion theorem or a proof of the KPZ profile. No priority claim is made for the inequality.

## Result

With the physical current and its zero-momentum correlation

\[
j_x=(\mathbf S_x\times\mathbf S_{x+1})^z,\qquad
G(t)=\sum_x\tau\!\left(\alpha_t(j_x)j_0\right),\qquad
\widetilde G(z)=\int_0^\infty e^{-zt}G(t)\,dt,
\]

the following bound holds for every real \(z>0\):

\[
\boxed{
\widetilde G(z)\geq
\frac{z}{8\left[z^2+\dfrac{1-\rho(z)}{2-\rho(z)}\right]},
\qquad
\rho(z)=\frac{2+z^2-z\sqrt{z^2+4}}{2}\in(0,1).
}
\]

In particular,

\[
\boxed{\liminf_{z\downarrow0}\widetilde G(z)\geq\frac18.}
\]

The [exact current identity](exact-structure.md) for \(M_2(t)=4\sum_xx^2C(x,t)\) therefore gives

\[
\boxed{
\liminf_{z\downarrow0}z^2\int_0^\infty e^{-zt}M_2(t)\,dt\geq1,
\qquad
\limsup_{t\to\infty}\frac{M_2(t)}{t}\geq1.
}
\]

Thus \(M_2(t)=o(t)\) is excluded. If a finite ordinary diffusion coefficient exists in the convention \(M_2(t)\sim2Dt\), it satisfies \(D\geq1/2\). No pointwise lower bound \(M_2(t)\geq t\), no existence of a diffusion coefficient, and no \(t^{4/3}\) asymptotic are inferred.

## Literature context

[Prosen, equations (2)–(11)](https://arxiv.org/html/1310.8629) establishes lower bounds from quadratically extensive almost-conserved operators and applies them to XXX. The stated Green–Kubo theorem assumes existence of both the time integral of the current correlation and its first time-weighted integral. Its XXX charge is the imaginary part of \(\sum_{x<y}\sigma_x^+\sigma_y^-\), hence proportional to the bilocal spin cross product used below. Here a smooth separation cutoff and a positive resolvent replace that long-time integrability assumption.

[Ilievski, De Nardis, Medenjak and Prosen, equations (9)–(12) and Appendix B](https://arxiv.org/html/1806.03288) obtain a divergent diffusion lower bound from the Drude-weight curvature and the infinite string tower. Their Appendix B uses a sector-resolved long-time expansion, and their string calculation uses hydrodynamic transport data. Those inputs are distinct from the elementary operator inequality derived here; a divergent transport coefficient alone would still not identify the required profile.

[Doyon, Theorem 5.3 and its preceding assumption](https://link.springer.com/article/10.1007/s10955-021-02863-6) obtains superdiffusion-exponent bounds from fractional extensivity together with additional space-time clustering. The relevant clustering is an explicit hypothesis, not a consequence of the ordinary finite-velocity locality bound. This indicates the extra dynamical information required to advance beyond a nonzero diffusion lower bound.

## Bilocal trial family

Work first on a periodic chain of length \(L\). Write \(\tau_L\) for its normalized trace and \(\mathcal L_L=[H_L,\cdot]\) for the self-adjoint Liouvillian on tracial operator Hilbert space. For a finitely supported real sequence \(f=(f_r)_{r\geq1}\), define

\[
Q_f^{(L)}=\sum_{x=1}^L\sum_{r\geq1}f_r q_{x,x+r},
\qquad
q_{x,y}=(\mathbf S_x\times\mathbf S_y)^z,
\qquad
J_L=\sum_{x=1}^Lj_x.
\]

Take \(L\) larger than twice the maximum separation plus a fixed margin, so that distinct local supports are not accidentally identified around the ring. Tracial orthogonality of distinct spin monomials gives

\[
\frac1L\tau_L\!\left[(Q_f^{(L)})^2\right]
=\frac18\sum_{r\geq1}f_r^2,
\qquad
\frac1L\tau_L(J_LQ_f^{(L)})=\frac{f_1}{8}.
\]

The coefficient \(1/8\) follows from the two orthogonal terms in \(q_{x,y}=S_x^xS_y^y-S_x^yS_y^x\), each of squared norm \(1/16\).

The essential improvement over a sharp cutoff is an exact expression for the commutator norm in terms of differences of \(f\).

## Commutator calculation

For three distinct ordered sites \(i<j<k\), set

\[
A_{ijk}=\big[(\mathbf S_i\times\mathbf S_j)\times\mathbf S_k\big]^z,
\qquad
B_{ijk}=\big[\mathbf S_i\times(\mathbf S_j\times\mathbf S_k)\big]^z.
\]

The vector identities, valid because different sites commute, give

\[
A_{ijk}=S_j^z(\mathbf S_i\cdot\mathbf S_k)-S_i^z(\mathbf S_j\cdot\mathbf S_k),
\]

\[
B_{ijk}=S_j^z(\mathbf S_i\cdot\mathbf S_k)-S_k^z(\mathbf S_i\cdot\mathbf S_j).
\]

Each contains four distinct three-spin monomials after the all-\(z\) term cancels. Two monomials are common to \(A\) and \(B\). Therefore

\[
\tau_L(A_{ijk}^2)=\tau_L(B_{ijk}^2)=\frac1{16},\qquad
\tau_L(A_{ijk}B_{ijk})=\frac1{32},\qquad
\tau_L[(A_{ijk}-B_{ijk})^2]=\frac1{16}.
\]

Triples with different support are orthogonal, since at least one unmatched site carries a traceless spin factor.

Let \(\delta_L=i\mathcal L_L\). The continuity equation in vector form is

\[
\delta_L\mathbf S_x=\mathbf S_{x-1}\times\mathbf S_x-\mathbf S_x\times\mathbf S_{x+1}.
\]

For \(r\geq2\), applying the product rule to \(q_{x,x+r}\) gives terms of type \(A\) at the left end and \(B\) at the right end. On summing with weights \(f_r\), the coefficients telescope into \(d_r=f_r-f_{r+1}\). For \(r=1\), the interaction on the same bond additionally gives \((S_x^z-S_{x+1}^z)/2\); these one-site terms cancel after summing over \(x\). The remaining exact expression is

\[
\begin{aligned}
\delta_LQ_f^{(L)}={}&d_1\sum_x(A_{x,x+1,x+2}-B_{x,x+1,x+2})\\
&+\sum_{r\geq2}d_r\sum_x
\big(A_{x,x+1,x+r+1}-B_{x,x+r,x+r+1}\big).
\end{aligned}
\]

For \(r\geq2\), the left-adjacent and right-adjacent triples have different support. Only the three consecutive sites in the first line require the \(A\)-\(B\) cross term. Hence

\[
\boxed{
\frac1L\tau_L\!\left[(\mathcal L_LQ_f^{(L)})^\dagger(\mathcal L_LQ_f^{(L)})\right]
=\frac1{16}(f_1-f_2)^2
+\frac18\sum_{r\geq2}(f_r-f_{r+1})^2.
}
\]

A smooth cutoff over separation scale \(R\) has charge norm squared of order \(R\), but commutator norm squared of order \(R^{-1}\). A sharp cutoff has a commutator norm of order one and loses this advantage.

## Resolvent inequality

For the positive operator \(z^2+\mathcal L_L^2\), Cauchy–Schwarz gives

\[
\frac1L\big(J_L,(z^2+\mathcal L_L^2)^{-1}J_L\big)_\tau
\geq
\frac{|\tau_L(J_LQ_f^{(L)})/L|^2}
{z^2\tau_L[(Q_f^{(L)})^2]/L+
\|\mathcal L_LQ_f^{(L)}\|_\tau^2/L}.
\]

Multiply by \(z\). The left side becomes the Laplace transform of the finite-volume total-current correlation per site. Its infinite-volume limit is \(\widetilde G(z)\): locality gives convergence at each fixed time, while the uniform estimate \(|\tau_L(J_L(t)J_L)/L|\leq1/8\) permits dominated convergence under the Laplace integral. Thus, with the thermodynamic limit taken first,

\[
\boxed{
\widetilde G(z)\geq\frac z8\,
\frac{f_1^2}{z^2\sum_{r\geq1}f_r^2+	frac12(f_1-f_2)^2+
\sum_{r\geq2}(f_r-f_{r+1})^2}.
}
\]

This holds for every finite-support real \(f\), independently of any Drude-weight or mixing hypothesis.

## Exact optimization

Normalize \(f_1=1\) and minimize the denominator. The positive quadratic form extends continuously to \(\ell^2(\mathbb N)\); finite-support sequences approximate its minimizer. Its Euler equations are

\[
(z^2+\tfrac32)f_2-f_3-\tfrac12=0,
\qquad
(z^2+2)f_r-f_{r-1}-f_{r+1}=0\quad(r\geq3).
\]

Let \(\rho\in(0,1)\) solve \(\rho+\rho^{-1}=z^2+2\). The decaying solution is

\[
f_1=1,\qquad f_r=\frac{\rho}{2-\rho}\rho^{r-2}\quad(r\geq2).
\]

Multiplying the Euler equations by \(f_r\) and summing, or summing the geometric series directly, gives the minimum

\[
E_{\min}(z)=z^2+\frac12(1-f_2)
=z^2+\frac{1-\rho}{2-\rho}.
\]

Substitution proves the displayed result. Since \(1-\rho(z)\sim z\), one has \(E_{\min}(z)\sim z\) and the lower bound tends to \(1/8\).

This is the optimal bound within this particular Cauchy–Schwarz trial family of separation-weighted bilocal cross products. No choice of \(f\) in that family makes its optimized bound diverge as \(z\downarrow0\). Improving the cutoff shape alone therefore cannot yield the expected superdiffusive divergence \(\widetilde G(z)\asymp z^{-1/3}\).

## Consequence and next step

The previously derived identity \(M_2''=8G\), with zero initial value and slope, gives

\[
\int_0^\infty e^{-zt}M_2(t)\,dt=\frac8{z^2}\widetilde G(z).
\]

The Laplace integral exists because \(0\leq M_2(t)\leq t^2/2\). If \(\limsup M_2(t)/t<1\), then for some \(c<1\), \(M_2(t)\leq ct\) at every sufficiently late time. The early-time contribution vanishes after multiplication by \(z^2\), while the late-time contribution is at most \(c\), contradicting the lower bound. This proves the stated \(\limsup\) consequence.

The result supplies an unconditional Abel-averaged lower transport scale. It leaves room for diffusion, superdiffusion, and ballistic contributions. In particular, it does not establish the momentum-dependent resolvent limit in [the equivalent criterion](resolvent-criterion.md).

It also gives a density-resolvent curvature bound. For \(R(k,z)=\int_0^\infty e^{-zt}F(k,t)\,dt\), finite-time locality and the ballistic moment bound justify

\[
-\partial_k^2R(0,z)=\int_0^\infty e^{-zt}M_2(t)\,dt
\geq\frac{1}{z\left[z^2+(1-\rho(z))/(2-\rho(z))\right]}.
\]

This is information at \(k=0\) for fixed \(z>0\), not uniform control on the joint scale \(k\asymp z^{2/3}\).

The useful obstruction uncovered here is specific: the complete bilocal trial family has finite optimized low-frequency strength. To obtain a divergent lower bound by this method, one must add genuinely new operator directions, such as multisite corrections that reduce the commutator cost, or an independently controlled family associated with the large-spin string tower. A further variational calculation should track both the charge norm and the commutator norm; approximate conservation alone is not enough.
