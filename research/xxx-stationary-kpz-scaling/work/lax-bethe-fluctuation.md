# Matching Lax and Bethe giant fluctuations

Date: 2026-10-29. Status: controlled limit of thermodynamic quadratic forms and an explicit third-cumulant comparison; not independently reviewed outside this exploration. No numerical computation was performed.

The stochastic Lax zero process and the zero-field Bethe giant-string ensemble have the same dressed thermodynamic covariance, including its nonlocal correction. The agreement extends beyond the Hessian: the extensive mixed third cumulant of two distinct normalized charge phases equals the nonlinear TBA response of their transfer-charge potentials. The diagonal third cumulant vanishes in both calculations.

The quadratic statement compares the long-cell zero linear-statistic covariance with the giant limit of the Yang–Yang Hessian. The cubic statement compares charge phases with centered thermodynamic transfer charges. A bounded boundary error between charges and zero potentials is not sufficient to transfer an extensive third cumulant, and no such transfer is assumed. These matches do not identify the full critical-cell point-process law or its physical-time dynamics.

## Zero-field label and fluctuation convention

Use the centered giant coordinate

\[
z=y+i\xi,\qquad
\xi=\frac{\varepsilon(s+1)}2>0,\qquad y=\varepsilon u.
\tag{1}
\]

Here \(s\geq1\) is a Bethe string length, not an auxiliary spin. At zero magnetic field,

\[
n_s=\frac1{(s+1)^2},\qquad
\rho_s(u)=
\frac1{4\pi(u^2+s^2/4)(u^2+(s+2)^2/4)}.
\tag{2}
\]

For a cell of physical length \(T\varepsilon^{-2}\), the mean giant intensity per unit \(T\) is

\[
\boxed{\rho_0(z)\,d^2z=\frac{d^2z}{2\pi|z|^4}.}
\tag{3}
\]

This is the exact intensity already matched to the randomized-boundary zero process in [the stochastic Lax note](stochastic-spin-lax.md).

Let \(\mathsf T\) denote the positive-kernel XXX scattering operator, with the convention
\(\rho^{\rm t}=a-\mathsf T\rho\). For a bare particle test \(f\), its dressing is

\[
f^{\rm dr}=(I+\mathsf T n)^{-1}f.
\]

The thermodynamic quadratic form is

\[
C_2(f,g)=\sum_s\int
\rho_s(1-n_s)f_s^{\rm dr}g_s^{\rm dr}\,du.
\tag{4}
\]

This is the inverse Hessian of the constrained Yang–Yang entropy, as derived in [the static-law note](giant-static-law.md#full-yangyang-relative-entropy). It retains fluctuations of the available-state density; it is not an independent particle-count covariance.

## Scattering becomes a planar Green operator

The bare string kernel is the finite Lorentzian sum

\[
\mathsf T_{ss'}
=(1-\delta_{ss'})a_{|s-s'|}
+2a_{|s-s'|+2}+\cdots+2a_{s+s'-2}+a_{s+s'},
\]

\[
a_r(u)=\frac{r}{2\pi(u^2+r^2/4)}.
\]

The absent \(a_0\) and endpoint terms do not alter its local giant limit. With \(w=v+i\eta\), the Riemann sum gives

\[
\boxed{
\mathsf T_{ss'}((y-v)/\varepsilon)
\longrightarrow
\frac1\pi\log\frac{(y-v)^2+(\xi+\eta)^2}
{(y-v)^2+(\xi-\eta)^2}
=4G_0(z,w),
}
\tag{5}
\]

where

\[
G_0(z,w)=\frac1{4\pi}
\log\frac{|z-\bar w|^2}{|z-w|^2}
\]

is the Dirichlet Green kernel of \(-\Delta\) on the upper half-plane. The logarithmic diagonal is interpreted as its locally integrable kernel.

The filling and label measure have the limits

\[
n_{s'}\sim\frac{\varepsilon^2}{4\eta^2},
\qquad
\sum_{s'}\int du'\sim2\varepsilon^{-2}\int d\eta\,dv.
\]

Consequently the giant dressing operator is

\[
\boxed{
\mathscr D=(I+G_0V)^{-1}
=L^{-1}(-\Delta),
\qquad
V(z)=\frac2{\xi^2},\qquad L=-\Delta+\frac2{\xi^2}.
}
\tag{6}
\]

The inverse uses the Friedrichs/regular boundary condition at \(\xi=0\). Equivalently,
\(\mathscr Df=f-L^{-1}(Vf)\). The next calculation controls this limit, including the microscopic-string boundary, rather than relying on the formal Riemann sum alone.

## Controlled discrete dressing limit

Put \(h=\varepsilon/2\), \(j=s+1\geq2\), \(\xi_j=hj\), and

\[
b_j=1-j^{-2},\qquad
f_{h,j}(y)=f(\xi_j,y),\qquad f\in C_c^\infty(\mathbb H).
\]

Use the physical boundary value at the absent string index, \(f_{h,1}=0\). The exact partially decoupled dressing equation, Fourier transformed in the scaled rapidity, is

\[
g_j-\kappa(hk)\bigl(b_{j-1}g_{j-1}+b_{j+1}g_{j+1}\bigr)
=f_j-\kappa(hk)(f_{j-1}+f_{j+1}),
\qquad \kappa(hk)=\frac1{2\cosh(hk)}.
\tag{7}
\]

Here \(g_j=f_{h,j}^{\rm dr}\). Define \(v=f-bg\). Then

\[
B_hv=W_hf,
\]

\[
\boxed{
B_h=h^{-2}\bigl[2I-P_h(S_++S_-)\bigr]+W_h,
\qquad
W_{h,j}=\frac2{\xi_j^2-h^2},
\quad P_h=\operatorname{sech}(hD_y).
}
\tag{8}
\]

The rapidity convolution kernel of \(P_h\) is the probability density
\(p_h(y)=(2h)^{-1}\operatorname{sech}(\pi y/(2h))\). This formulation avoids multiplying a generic smooth test's Fourier transform by an exponentially growing \(\cosh\).

Multiplication of (8) by \(h^2b_j/2\) gives

\[
v_j=\frac{b_j}{2}p_h*(v_{j-1}+v_{j+1})+j^{-2}f_j.
\tag{9}
\]

Its positive sub-Markov resolvent and the boundary value \(v_1=0\) give

\[
\|v\|_\infty\leq\|f\|_\infty,
\qquad
\boxed{\|g\|_\infty\leq\frac83\|f\|_\infty.}
\tag{10}
\]

The inverse can equally be defined in the finite-energy class of (8); its nonnegative Fourier quadratic form consists of the discrete gradient term, the term \(2(1-\operatorname{sech}(hk))/h^2\), and \(W_h\). The compact source is continuous in that energy norm.

An exact Green kernel identifies the limit. Put \(\alpha=h|k|\), and let

\[
V_j=e^{-j\alpha}\left(\sinh\alpha+\frac{\cosh\alpha}{j}\right),
\]

\[
U_j=V_j-e^{j\alpha}
\left(-\sinh\alpha+\frac{\cosh\alpha}{j}\right).
\]

These solve the homogeneous recurrence for
\(2\cosh\alpha/b_j-S_+-S_-\), with \(U_1=0\), \(U_2=2\sinh^3\alpha\), and \(V\) decaying. Relative to the measure \(h\sum_\ell\), the Green kernel of \(B_h(k)\) is

\[
\Gamma_h(k;j,\ell)
=\frac{h\cosh\alpha}{2\sinh^3\alpha}
U_{\min(j,\ell)}V_{\max(j,\ell)}.
\tag{11}
\]

At \(k=0\), use its continuous limit. Positivity and monotonicity of the resolvent in \(\operatorname{sech}(hk)\) give

\[
\boxed{
0\leq\Gamma_h(k;j,\ell)\leq\Gamma_h(0;j,\ell)
=\frac{\xi_{\min(j,\ell)}^2-h^2}{3\xi_{\max(j,\ell)}}.
}
\tag{12}
\]

For \(\xi_j,\xi_\ell\) in interior compact sets, (11) converges uniformly at fixed \(k\) to the Green kernel of
\(-\partial_\xi^2+k^2+2/\xi^2\):

\[
G_k(\xi,\eta)=
\frac{[\lambda\cosh(\lambda\xi_<)-\sinh(\lambda\xi_<)/\xi_<]
e^{-\lambda\xi_>}[\lambda+1/\xi_>]}
{\lambda^3},\qquad\lambda=|k|,
\tag{13}
\]

with \(G_0(\xi,\eta)=\xi_<^2/(3\xi_>)\). The notation \(G_0\) in this one-dimensional Fourier formula denotes the zero Fourier mode; the planar Dirichlet kernel in (5) is a different kernel.

If the source support has \(a\leq\xi\leq b\), (12) and the rapidity-Schwartz bounds of \(\widehat f(\xi,k)\) give an integrable Fourier majorant, uniform in \(h\) and target \(\xi\) on an interior compact. Riemann-sum convergence followed by dominated Fourier inversion therefore proves

\[
\boxed{
f_h^{\rm dr}(\xi_j,y)\longrightarrow\mathscr Df(\xi_j,y)
}
\tag{14}
\]

uniformly in all \(y\) and locally uniformly in \(\xi>0\).

The same positive Green bound controls the omitted boundary. Below the source support, integration of the rapidity kernel gives

\[
|f_h^{\rm dr}(\xi_j,y)|\leq C_f\xi_j^2.
\tag{15}
\]

Consequently

\[
h\sum_{\xi_j<\eta}\int
\frac{|f_h^{\rm dr}(\xi_j,y)|^2}{(\xi_j^2+y^2)^2}\,dy
\leq C_f\eta^2.
\]

The global bound (10) likewise makes the contribution from
\(\xi_j^2+y^2>R^2\) at most \(C_fR^{-2}\). The exact discrete density weight has denominator
\([y^2+(\xi_j-h)^2][y^2+(\xi_j+h)^2]\geq(\xi_j^2+y^2)^2/4\), so these bounds also control that weight. They prove the full weighted covariance limit, including both tails.

## Exact quadratic match

For bare tests scaled as in (1), (2), (4), and (14)–(15) give

\[
\boxed{
\lim_{\varepsilon\downarrow0}\varepsilon^{-2}C_2(f_\varepsilon,g_\varepsilon)
=\Sigma_{\rm TBA}(f,g)
=\int_{\mathbb H}\frac{(\mathscr Df)(z)(\mathscr Dg)(z)}{2\pi|z|^4}\,d^2z.
}
\tag{16}
\]

This is a controlled limit of thermodynamic Hessians. It does not assume uniform finite-cell large deviations at fixed critical cell length.

Now invert \(\zeta=-1/z=x+ia\), and write \(\Phi(\zeta)=f(-1/\zeta)\). Since \(a=\xi/|z|^2\),

\[
L_z(\Phi\circ I)=|z|^{-4}(L_\zeta\Phi)\circ I,
\qquad
|z|^{-4}d^2z=d^2\zeta.
\tag{17}
\]

Dressing therefore transforms as a scalar. Equation (16) becomes

\[
\boxed{
\Sigma_{\rm TBA}(f,g)
=\frac1{2\pi}
\left\langle L_\zeta^{-1}\Delta_\zeta\Phi,
L_\zeta^{-1}\Delta_\zeta\Psi\right\rangle_{L^2(\mathbb H)}
=\Sigma_{\rm zero}(f,g).
}
\tag{18}
\]

The last expression is exactly the covariance of the long-interval Lax zero linear statistics derived in [the stochastic Lax note](stochastic-spin-lax.md#a-positive-covariance-operator). Both minus signs in \(\mathscr D=L^{-1}(-\Delta)\) cancel in the bilinear form. The agreement includes the nonlocal contribution that distinguishes the zero process from independent Poisson counts.

## The matched spectral observable

The potential charge normalization is fixed by string-charge duality rather than inferred from covariance. The thermodynamic fusion eigenvalue kernel is

\[
G_{nm}(u)=\sum_{r=1}^{\min(n,m)}a_{|n-m|-1+2r}(u).
\tag{19}
\]

[Ilievski, Quinn, De Nardis and Brockmann, equations (22)–(25)](https://arxiv.org/html/1512.04454v2), derive this additive charge kernel in the thermodynamic limit. Their auxiliary index is \(n=2s_{\rm aux}\). In the convention of this unit, the bare eigenvalue of \(X_{s_{\rm aux}}(\lambda)\), up to its scalar centering, is \(-2\pi G_{nm}(u-\lambda)\). The factor is fixed at the fundamental point by \(X_{1/2}(0)=2H\) and the string energy \(-\pi a_m\).

With \(\varepsilon(s_{\rm aux}+1/2)\to\xi\), the giant limit of (19) gives

\[
\boxed{
f_z(w)=-4\pi G_0(z,w)
=-\log\frac{|z-\bar w|^2}{|z-w|^2},
\qquad
F_z:=\mathscr Df_z=-4\pi G_L(z,\cdot).
}
\tag{20}
\]

Here \(G_L\) is the positive Green kernel of \(L\). In terms of hyperbolic distance,

\[
G_L(z,w)=\frac{Q_1(q)}{2\pi},\qquad
q=\cosh d(z,w),\qquad
Q_1(q)=q\operatorname{arccoth}q-1.
\tag{21}
\]

The microscopic phase normalization is also exact:
\(\mathcal Q_\varepsilon/\xi_\varepsilon=\sum_{\rm cell}X_s\). Thus the normalized phase
\(P_z=\mathcal Q_z/\xi\) is the continuum fluctuation of this centered transfer-charge potential.

The bare potential has a divergent mean at the small-label boundary, or at infinity after inversion. It is not an ordinary finite-mean count test. Its dressed image is logarithmic at its source, quadratic at the real boundary, and decays quadratically at infinity; the quadratic and cubic fluctuation forms below are finite. The physical Green boundary condition, source mollification, or the finite transfer-charge regularization specifies this centered observable. Arbitrary compact cutoffs of the bare potential need not select the same boundary fluctuation.

The physical discrete Green source also gives controlled convergence for these noncompact bare charges. In rapidity Fourier space, the exact fusion kernel satisfies
\(G=\kappa(I+\mathsf T)\). After dressing and Fourier transformation in the scaled rapidity \(y\), its \(n\)-th source column therefore obeys

\[
b_j\widehat F_{h,j}(k)=-4\pi h\,J_{h|k|}^{-1}(j,n),
\qquad J_\alpha=2\cosh\alpha/b-S_+-S_-.
\tag{21a}
\]

Fourier inversion with the rescaled rapidity then gives \(F_h\to-4\pi G_L\). The Green solutions used in (11) bound this convergence without cutting off the bare potential. For a source height tending to \(\eta>0\), a sufficient uniform envelope is

\[
\sup_y|F_h(\xi_j,y)|\leq C
\begin{cases}
\xi_j^2,&\xi_j\leq\eta/2,\\
1+\log_+\!\dfrac1{|\xi_j-\eta_h|+h},&\eta/2\leq\xi_j\leq2\eta,\\
\xi_j^{-1},&\xi_j\geq2\eta.
\end{cases}
\tag{21b}
\]

For the middle bound, compare the massive discrete Green kernel with
\(e^{-\alpha|j-n|}/(2\sinh\alpha)\), using (12) at low frequency. For the lower and upper regions, the regular solution divided by \(j^2-1\) is increasing and \(jV_j\) is decreasing; their discrete Wronskian signs give the stated powers. Positivity also supplies the exact rapidity \(L^1\) mass from the zero Fourier mode. These estimates prove strong weighted \(L^p\) convergence for every \(p>1\), both in the density weight needed below and in \(\xi^{-2}d\xi\,dy\). The logarithmic source strip contributes at most \(C r(1+|\log r|^p)\), so it is uniformly integrable.

## Nonlinear TBA third response

The third response must vary both filling and available-state density. At finite TBA labels, write

\[
F=(I+\mathsf Tn)^{-1}f,\quad
G=(I+\mathsf Tn)^{-1}g,\quad
H=(I+\mathsf Tn)^{-1}h,
\]

\[
w=\rho(1-n),\qquad
\mathsf T^{\rm dr}=(I+\mathsf Tn)^{-1}\mathsf T.
\]

Differentiating the quadratic susceptibility with respect to a positive Gibbs source \(h\) gives

\[
\boxed{
\begin{aligned}
C_3(f,g,h)=\int w\bigl[&(1-2n)FGH\\
&-F\mathsf T^{\rm dr}(n(1-n)GH)
-G\mathsf T^{\rm dr}(n(1-n)FH)\\
&-H\mathsf T^{\rm dr}(n(1-n)FG)\bigr].
\end{aligned}
}
\tag{22}
\]

The integral includes the string sum. To check the variation, \(\partial_h n=n(1-n)H\),
\(\partial_hF=-\mathsf T^{\rm dr}(n(1-n)HF)\), and
\(\partial_h\rho=(I+n\mathsf T)^{-1}(wH)\). Substitution and symmetry of the dressed kernel give (22). Omitting the last line arising from available-state variation would give an incorrect cubic response.

In inverted giant coordinates, the reference intensity is \(1/(2\pi)\). With

\[
S=L^{-1}V,\qquad V=2/a^2,\qquad \mathscr D=I-S,
\]

the continuum trilinear form is

\[
\boxed{
\mathcal C_3(f,g,h)
=\frac1{2\pi}\int
\bigl[FGH-FS(GH)-GS(FH)-HS(FG)\bigr],d^2\zeta.
}
\tag{23}
\]

This is the nonlinear response of the same continuum dressed thermodynamic functional whose Hessian is (18). For the Green potentials (20), every displayed integral converges with its prescribed boundary condition.

For these physical charge sources, the three nonlinear terms also follow as controlled limits of (22). The positive discrete operator \(S_h=\mathsf T^{\rm dr}n(1-n)\) is symmetric in the measure \(n(1-n)\sum_sdu\), has uniformly bounded row mass, and its giant-compact row mass tends to one. The Green convergence and positivity give strong convergence to \(S\) on finite \(L^p(\xi^{-2}d^2z)\) spaces. Thus products of the strongly convergent dressed Green sources can be passed through \(S_h\).

For completeness, their density-weighted tails are controlled separately. If \(H_h(\eta)=\sup_y|F_{j,h}F_{k,h}|\), the zero-frequency Green bound gives

\[
\sup_y|S_h(F_{j,h}F_{k,h})(\xi,y)|
\leq C h\sum_\eta
\frac{\min(\xi,\eta)^2}{\max(\xi,\eta)\eta^2}H_h(\eta).
\tag{23a}
\]

Here \(H_h=O(\eta^4)\) near zero, \(O(\eta^{-2})\) at infinity, with uniformly integrable logarithmic peaks near its fixed source heights. Splitting the sum at \(\eta=\xi\) bounds the result by \(C\xi^2\) near zero and \(C\xi^{-1}\) at infinity, with a uniform bound on intervening compact sets. The same weighted-tail argument used for (16), followed by Cauchy–Schwarz, passes every term in (22) to (23). This controls the giant limit of the thermodynamic third-cumulant form for the selected transfer charges; it still does not exchange that thermodynamic limit with a finite critical-cell law.

## Explicit non-Gaussian match

Take two distinct labels, and use inverted coordinates \(A=x+ia\), \(B=t+ib\). Put

\[
q=\cosh d(A,B)>1,\qquad
\ell=\operatorname{arccoth}q,
\]

\[
m=q-(q^2-1)\ell,\qquad Q=q\ell-1.
\]

For their Green-potential charges, direct evaluation of (23) gives

\[
\boxed{
\mathcal C_3(f_A,f_A,f_B)
=\mathcal C_3(f_A,f_B,f_B)
=2ab(q-m)Q
=2ab(q^2-1)\ell(q\ell-1).
}
\tag{24}
\]

This is positive for distinct labels and tends to zero as they coincide.

A useful verification reduces the integral to a one-variable Green equation. The dressed source is \(F_A=-2Q_1(q_A)\), and

\[
S(F_A^2)=R(q_A),\qquad
R(q)=2[1-(q^2-1)(\operatorname{arccoth}q)^2].
\tag{25}
\]

The identity follows by applying \(2-\Delta_{\mathbb H}\) to \(R\), which gives \(8Q_1^2\). Let \(J(q)=4Q_1(q)^2-R(q)\). The bi-Green identity in the Lax note, \(L^{-1}F_A=-K_A/2\) with \(K_A(X)=a\,\operatorname{Im}(X)m(q_A(X))\), reduces (23) to

\[
\mathcal C_3(f_A,f_A,f_B)
=-2L^{-1}\left[
J(q_A)-4\frac a{\operatorname{Im}X}m(q_A)Q_1(q_A)
\right](B).
\tag{26}
\]

For \(F(q)=(q-m(q))Q_1(q)\), elementary differentiation gives

\[
F'(q)=\frac{J(q)}2,
\qquad
2F(q)-(q^2-1)F''(q)=4m(q)Q_1(q).
\tag{27}
\]

Equations (27) show that \(2abF(q)\) solves exactly (26). It is bounded, quadratic at the real boundary, and regular at coincidence. Bounded uniqueness follows from the positive proper barrier \(q_A(B)\), which satisfies \(L_Bq_A=0\), and the maximum principle on \(\{q_A<R\}\). No false decay-at-infinity condition is imposed on the bounded solution.

On the stochastic side, let \(P_i=\mathcal Q_i/\xi_i\), with inverted height \(a_i=\xi_i/D_i\). The [pair phase generator](boundary-charge-phase.md#collective-phase-law) gives

\[
\lim_{T\to\infty}\frac1T\mathbb E[A_i(T)^2A_j(T)]
=2\int\rho(z)r_i(z)h'(z)\,dz,
\]

where \(-\mathcal Gh=z-m\) is the centered Poisson equation of the pair-angle diffusion and
\(r_i(z)=\xi_j(1-z^2)/D_j\). Its divergence-form solution has derivative

\[
h'(z)=\frac{D_iD_j}{\xi_i\xi_j}
\frac{(q-z)\log\frac{q+1}{q-z}-(q-1)\ell(z+1)}{1-z^2}.
\tag{28}
\]

Substitution in the stationary angle density gives

\[
\lim_{T\to\infty}\frac1T\mathbb E[A_i(T)^2A_j(T)]
=\frac{2D_i}{\xi_i}(q-m)Q.
\]

Multiplying by the phase normalizations proves

\[
\boxed{
\lim_{T\to\infty}\frac{\operatorname{cum}(P_i,P_i,P_j)}T
=\lim_{T\to\infty}\frac{\operatorname{cum}(P_i,P_j,P_j)}T
=2a_i a_j(q-m)Q.
}
\tag{29}
\]

This equals (24) exactly. At coincidence it is zero, consistently with the exact one-label Brownian phase. The match tests the nonlinear dressing response, not merely the already matched covariance.

## Limit of the identification

Three static data now agree: the giant particle intensity, the full dressed quadratic covariance for compact label tests, and the selected non-Gaussian extensive third cumulants of centered transfer-charge potentials. The spectral observable behind the charge comparison is the Dirichlet logarithmic occupation potential with its physical Green boundary condition.

The third-cumulant statement is deliberately about phases and thermodynamic charges. The Lax zero potential differs from the stationary phase by an \(O_{L^2}(1)\) endpoint term. That is sufficient for its central limit law and covariance per unit length, but is insufficient by itself for an extensive third-cumulant comparison: a mixed expectation between the endpoint term and a squared bulk fluctuation can be of order \(T\). No higher-cumulant transfer across that endpoint term is claimed here.

The Yang–Yang Hessian and nonlinear response also do not construct the full probability measure at a fixed critical cell length. Uniform Bethe counting, descendant effects, and endpoint data remain relevant there. The [finite-chain periodic-transfer/Lax limit](finite-transfer-lax.md) identifies another genuine spectral ensemble, but its trace zeros must be distinguished from these randomized-boundary zeros and from Baxter roots.

The results strengthen the proposed giant static identification. They do not yet determine physical-time evolution or the stationary KPZ profile.
