# A source-weighted spectral measure for the periodic Ishimori chain

Date: 2026-10-29. Status: analytic finite-volume reduction and exact phase-volume identities, not independently reviewed. No numerical computation was performed.

The periodic classical spin chain admits an explicit positive frequency measure for its stationary spin two-point function. Its frequencies are derivatives of spectral actions, and its weights are Fourier coefficients of spins reconstructed from the monodromy and divisor. Integrating global rotations leaves only three axial harmonics. The total-spin marginal, and hence the total volume of every reduced action slice, is an explicit piecewise polynomial.

These statements concern a finite ring with product uniform initial law. They do not establish convergence to the selected infinite Ishimori flow or its KPZ profile. The [physical packet theorem](continuum-spin-chain-packet.md) makes that selected spin profile the relevant continuum observable; the present note identifies the spectral measure whose asymptotics would address it.

## Finite-ring equilibrium

Let \(L\geq2\), let \(\boldsymbol n_r\in S^2\), and interpret indices modulo \(L\). Use

\[
\{n_r^a,n_s^b\}=\delta_{rs}\epsilon^{abc}n_r^c,
\qquad
H=-\kappa\sum_{r=0}^{L-1}
\log\frac{1+\boldsymbol n_r\cdot\boldsymbol n_{r+1}}2,
\qquad \kappa>0.
\tag{1}
\]

Then \(\dot F=\{F,H\}\) gives

\[
\dot{\boldsymbol n}_r
=\kappa\boldsymbol n_r\times
\left[
\frac{\boldsymbol n_{r+1}}{1+\boldsymbol n_r\cdot\boldsymbol n_{r+1}}
+\frac{\boldsymbol n_{r-1}}{1+\boldsymbol n_{r-1}\cdot\boldsymbol n_r}
\right].
\tag{2}
\]

The two terms both occur when \(L=2\), consistently with the two directed bonds in (1). Under

\[
d\mu_L=\prod_{r=0}^{L-1}\frac{d\Omega(\boldsymbol n_r)}{4\pi},
\tag{3}
\]

all bond energies are finite almost surely. Every term in \(H\) is nonnegative, so conservation gives

\[
1+\boldsymbol n_r(t)\cdot\boldsymbol n_{r+1}(t)
\geq2e^{-H/\kappa}>0.
\tag{4}
\]

Each finite-ring trajectory therefore stays in a compact smooth region and exists for all time. Hamiltonian Liouville invariance proves that (3) is stationary. This finite-volume argument does not require an infinite-volume existence theorem at the critical endpoint. The focusing Ablowitz–Ladik correspondence and its time convention are recorded in [the spectral-law note](ablowitz-ladik-spectral-law.md), using [Angelopoulos–Killip–Visan](https://arxiv.org/abs/1807.08801).

The finite-ring Hasimoto ensemble is constrained. After fixing the first spin, only the first \(L-1\) stereographic edge coordinates are independent with the Cauchy law; the closing edge is determined by spin closure. The parallel frame can have a diagonal holonomy, yielding a twisted Ablowitz–Ladik boundary condition. Replacing this by \(L\) independent ordinary periodic Cauchy coefficients changes the finite-volume ensemble.

## Spectral curve and spin reconstruction

Write \(S_r=\boldsymbol n_r\cdot\boldsymbol\sigma\) and

\[
P(q)=(qI+S_{L-1})\cdots(qI+S_0),
\qquad
\det P(q)=(q^2-1)^L,
\tag{5}
\]

\[
\tau(q)=\operatorname{tr}P(q)
=2q^L+\sum_{a=2}^{L}c_aq^{L-a},
\qquad
c_2=|\boldsymbol J|^2-L,
\qquad
\boldsymbol J=\sum_r\boldsymbol n_r.
\tag{6}
\]

If \(\Pi\) exchanges the two matrix factors, the single-site spin bracket gives

\[
\{P_1(q),P_2(q')\}
=\left[\frac{i\Pi}{q-q'},P_1(q)P_2(q')\right].
\]

Taking both matrix traces makes the coefficients of \(\tau\) commute. They are real after the parity convention \(i^{-a}c_a\in\mathbb R\). The spectral curve is

\[
\mathcal C:\quad
\nu^2=\tau(q)^2-4(q^2-1)^L.
\tag{7}
\]

The leading two degrees cancel in the discriminant. At generic \(\boldsymbol J\ne0\), its degree is \(2L-2\) and its genus is \(g=L-2\).

The Hamiltonian is a spectral function. Since \(I+S_r=2|v_r\rangle\langle v_r|\),

\[
\frac{|\tau(1)|^2}{4^L}
=\prod_r|\langle v_{r+1},v_r\rangle|^2
=\prod_r\frac{1+\boldsymbol n_r\cdot\boldsymbol n_{r+1}}2,
\]

and hence

\[
H=\kappa\bigl[2L\log2-\log|\tau(1)|^2\bigr].
\tag{8}
\]

The trace alone does not reconstruct a spin. The full matrix polynomial does: on the non-antipodal locus, \(P(1)\) has rank one and

\[
\boxed{
S_0=2\frac{P(1)^\dagger P(1)}{\operatorname{tr}[P(1)^\dagger P(1)]}-I,
\qquad
P_{\rm next}(q)=\frac{P(q)(qI-S_0)}{q^2-1}.
}
\tag{9}
\]

The quotient is polynomial. Repeating (9) reconstructs the ordered spins, with no ambiguity from a global rotation once the full laboratory-frame matrix is retained.

Here is a constructive separated chart for that matrix. Put

\[
P=\begin{pmatrix}A&B\\ C&D\end{pmatrix},
\qquad
B(q)=b\prod_{a=1}^{L-1}(q-x_a),
\qquad y_a=A(x_a).
\tag{10}
\]

On the generic chart, the spin Poisson relation gives

\[
\{x_a,\log y_b\}=-i\delta_{ab},
\qquad
p_a=i\log y_a,
\qquad
Q=i\log b,
\qquad
m=J_z,
\qquad \{Q,m\}=1,
\tag{11}
\]

with the cross brackets zero. These are the logarithmic separation coordinates of the rational monodromy construction; the general method is described in [Sklyanin, Section 3.1](https://arxiv.org/pdf/solv-int/9504001).

The interpolation equations

\[
\tau(x_a)=y_a+\frac{(x_a^2-1)^L}{y_a}
\tag{12}
\]

determine \(c_2,\ldots,c_L\). The derivatives with respect to \(p_a\) are the nonzero generic diagonal factors

\[
-i\left[y_a-\frac{(x_a^2-1)^L}{y_a}\right],
\]

followed by an invertible Vandermonde matrix. Thus those \(L-1\) spectral integrals, together with \(J_z\), are generically independent. Their regular compact common levels are Liouville tori of dimension \(L\). The exceptional algebraic sets have zero product sphere measure.

Given the divisor points \((x_a,y_a)\), \(b\), and \(m\), interpolate \(A\) using its leading terms \(q^L+mq^{L-1}\) and its values \(A(x_a)=y_a\). Then put \(D=\tau-A\) and \(C=[AD-(q^2-1)^L]/B\), and apply (9). This specifies the spin observable before any stationary average is taken.

## The extra rotational action

Fix \(\boldsymbol J=j e_3\) and quotient the remaining axial rotation. This reduced phase space has real dimension \(2L-4=2g\). In the aligned frame the leading coefficient of \(B\) vanishes, so its degree becomes \(g\). The \(g\) finite separated roots give the reduced divisor; its leading coefficient supplies the axial reconstruction angle conjugate to \(j\).

For a spectral eigenvalue

\[
y(q)=\frac{\tau(q)+\nu(q)}2,
\]

the separated differential is \(i\log y(q)\,dq\). Its derivatives are

\[
\partial_{c_a}[i\log y(q)]\,dq
=\frac{iq^{L-a}\,dq}{\nu(q)},\qquad a=3,\ldots,L,
\tag{13}
\]

\[
\partial_j[i\log y(q)]\,dq
=\frac{2ijq^{L-2}\,dq}{\nu(q)}.
\tag{14}
\]

The first set is holomorphic, while (14) has simple poles at the two infinities. Thus ordinary Abel inversion determines the reduced divisor, and a third-kind integral retains the axial reconstruction phase. Equivalently, apply [Gavrilov, Theorem 2.1](https://www.math.univ-toulouse.fr/~gavrilov/publications/22.pdf) to \(P-\tau I/2\), whose regular leading coefficient is \(\boldsymbol J\cdot\boldsymbol\sigma\): the fixed-vector isospectral manifold is an open part of a generalized Jacobian with a \(\mathbb C^\times\) extension over the ordinary Jacobian. The extension is the complexified axial rotation.

Consequently a full regular real chart can use actions and angles

\[
(I,j,m;\theta,\psi,\chi),\qquad
I\in\mathbb R^g,\quad -j<m<j,
\tag{15}
\]

with primitive \(2\pi\) angle periods. Here \(j=|\boldsymbol J|\), \(m=J_z\), \(\psi\) reconstructs rotation about \(\boldsymbol J\), and \(\chi\) is the azimuth of \(\boldsymbol J\). The physical rotations act on vectors and have period \(2\pi\); no spinor \(4\pi\) factor belongs in the volume. The Hamiltonian has the form

\[
H=H(I,j),\qquad
\dot\theta=\omega:=\nabla_IH,\qquad
\dot\psi=\Omega:=\partial_jH,\qquad
\dot\chi=0.
\tag{16}
\]

These coordinates are local on the regular action base. Connected torus components are counted once, and overlapping charts can be handled by a partition depending only on actions. No global single-valued action chart is assumed.

## Exact phase volume and total-spin law

The area form of each unit sphere is canonical in \((\phi,n^z)\). Therefore (3) becomes

\[
d\mu_L=2^{-L}\,dI\,dj\,dm\,
\frac{d^g\theta\,d\psi\,d\chi}{(2\pi)^L}
\tag{17}
\]

on every primitive action chart, with the understood sum over components. In particular the conditional angles are uniform. There is no independent choice of a divisor measure.

Let \(V_L(j)\) denote the total \(g\)-dimensional action volume at fixed \(j\), with component multiplicity. Integrating \(m\in[-j,j]\) gives the radial total-spin density

\[
p_L(j)=2^{1-L}jV_L(j).
\tag{18}
\]

This density can be evaluated without solving the spectral action map. Under (3), \(J_z\) is a sum of \(L\) independent uniform variables on \([-1,1]\). Its density for \(j>0\) is

\[
f_L(j)=\frac1{2^L(L-1)!}
\sum_{a=0}^{L}(-1)^a\binom La(L-2a-j)_+^{L-1}.
\tag{19}
\]

Rotational invariance also gives

\[
f_L(m)=\int_{|m|}^{L}\frac{p_L(j)}{2j}\,dj.
\]

Differentiating (19), away from its finitely many knots, yields

\[
\boxed{
p_L(j)=\frac{j}{2^{L-1}(L-2)!}
\sum_{a=0}^{L}(-1)^a\binom La(L-2a-j)_+^{L-2},
\quad 0<j<L,
}
\tag{20}
\]

and therefore

\[
\boxed{
V_L(j)=\frac1{(L-2)!}
\sum_{a=0}^{L}(-1)^a\binom La(L-2a-j)_+^{L-2}.
}
\tag{21}
\]

For \(L=2\), the zeroth truncated power means the indicator of a positive argument; \(V_2=1\) on \((0,2)\). For \(L=3\), \(V_3(j)=2j\) below one and \(3-j\) above one. The same constants follow from the bending actions \(|\boldsymbol n_0+\cdots+\boldsymbol n_r|\): their primitive rotations give a triangle-inequality polytope whose slice volume is (21). This supplies a normalization independent of the spectral coordinate topology.

In particular \(\mathbb E j^2=L\), and \(j/\sqrt L\) tends to the norm of a three-dimensional centered Gaussian with component variance \(1/3\). Equations (20)–(21) fix a marginal and an action-volume constraint; they do not determine the joint distribution of the remaining spectral actions or the spin form factors.

## Axial frequency selection

Define the normalized stationary correlation

\[
C_{L,r}(t)=3\mathbb E_{\mu_L}[n_r^z(t)n_0^z(0)]
=\mathbb E_{\mu_L}[\boldsymbol n_r(t)\cdot\boldsymbol n_0(0)].
\tag{22}
\]

The second equality follows from global rotational invariance. In a body frame with total spin \(je_3\), reconstruct vectors \(\boldsymbol u_r(I,j,\theta)\). The actual vectors are obtained by an overall orientation and an axial rotation through \(\psi\). Use circular components

\[
u_r^0=u_r^z,
\qquad
u_r^{\pm}=(u_r^x\pm iu_r^y)/\sqrt2.
\tag{23}
\]

Rotation through \(\psi\) multiplies \(u_r^s\) by \(e^{is\psi}\), with \(s\in\{-1,0,1\}\). Thus a vector spin has only these three axial harmonics. Expand the remaining dependence as

\[
u_{r,s,\ell}(I,j)
=\int_{\mathbb T^g}u_r^s(I,j,\theta)e^{-i\ell\cdot\theta}
\frac{d^g\theta}{(2\pi)^g},
\qquad \ell\in\mathbb Z^g.
\tag{24}
\]

The global orientation cancels from the dot product in (22). Integrating it and the initial axial angle in (17) gives the exact formula

\[
\boxed{
C_{L,r}(t)=2^{1-L}\sum_{\alpha}
\int_{\mathcal A_\alpha}j\,dj\,dI
\sum_{s=-1}^{1}\sum_{\ell\in\mathbb Z^g}
u_{r,s,\ell}\overline{u_{0,s,\ell}}
e^{it(\ell\cdot\omega+s\Omega)}.
}
\tag{25}
\]

The chart notation includes the action partition described after (16). Parseval and boundedness of the spins justify the correlation formula in \(L^2\); no pointwise convergence of the Fourier series is required. The frequency \(s\Omega\) is essential. Discarding the generalized-Jacobian phase would remove a genuine part of the spin observable.

For \(q=2\pi a/L\), put

\[
u_{q,s,\ell}=L^{-1/2}\sum_{r=0}^{L-1}e^{-iqr}u_{r,s,\ell}.
\tag{26}
\]

Translation invariance turns (25) into

\[
\widehat C_L(q,t):=\sum_r e^{-iqr}C_{L,r}(t)
=\int_{\mathbb R}e^{it\lambda}\,d\nu_{L,q}(\lambda),
\tag{27}
\]

where

\[
\boxed{
d\nu_{L,q}
=2^{1-L}\sum_\alpha\int_{\mathcal A_\alpha}j\,dj\,dI
\sum_{s=-1}^{1}\sum_{\ell\in\mathbb Z^g}
|u_{q,s,\ell}|^2\,
\delta_{\ell\cdot\omega+s\Omega}.
}
\tag{28}
\]

This is a positive measure of total mass one, because \(\widehat C_L(q,0)=1\). The trace density of states is a different measure: (28) retains precisely the spin source weights.

At zero momentum, \(\sum_r\boldsymbol u_r=je_3\). Only \((s,\ell)=(0,0)\) remains, with weight \(j^2/L\), so

\[
\nu_{L,0}=\delta_0.
\tag{29}
\]

At a fixed site the orthogonal projection onto functions of the conserved total vector is \(\mathbb E[\boldsymbol n_r\mid\boldsymbol J]=\boldsymbol J/L\), by permutation symmetry of the initial law. It contributes exactly \(1/L\) to (22). This contribution cancels at every nonzero allowed momentum. Other zero-frequency contributions are not excluded by this calculation.

For a packet \(\sqrt{3/N}\sum_r f(r/N)n_r^z\), the squared norm of this conserved projection is

\[
\frac{|\sum_r f(r/N)|^2}{NL}
\sim\frac NL\left|\int f(u)\,du\right|^2.
\tag{29a}
\]

Thus \(L/N\to\infty\) removes a specific finite-volume atom for general packets, not merely a geometric wraparound effect.

## Momentum selection and conditional weight

Let \(W_q(I,j)=\sum_{s,\ell}|u_{q,s,\ell}|^2\). The unit length of every reconstructed spin and discrete Parseval give, before action averaging,

\[
W_0=\frac{j^2}{L},\qquad
\sum_qW_q=L.
\tag{29b}
\]

Conditioning only on \(j\), permutation symmetry makes all off-diagonal scalar products equal. Since their sum is \(j^2-L\), the conditional total mass at every nonzero allowed momentum is

\[
\mathbb E[W_q\mid j]=\frac{L^2-j^2}{L(L-1)},\qquad q\ne0.
\tag{29c}
\]

Conditioning on the entire spectral curve does not retain that permutation symmetry, so (29c) is not a per-curve identity.

There is nevertheless an exact per-torus momentum selection rule. Cyclic shift preserves all spectral integrals and the total spin. On a regular torus component that it preserves, it commutes with the full family of action flows and therefore acts by an angle translation. Its \(L\)-th power is the identity, so in a local primitive chart

\[
(\theta,\psi)\longmapsto(\theta,\psi)+\frac{2\pi}{L}(w_{\rm red},w_{\rm ax}),
\qquad (w_{\rm red},w_{\rm ax})\in\mathbb Z^{g+1}.
\]

The integer vector is locally constant on the regular action base. Since the momentum source transforms by \(e^{iq}\),

\[
\boxed{
q=\frac{2\pi a}{L},\quad u_{q,s,\ell}\ne0
\quad\Longrightarrow\quad
\ell\cdot w_{\rm red}+s w_{\rm ax}\equiv a\pmod L.
}
\tag{29d}
\]

If the shift cycles through \(d\mid L\) components, apply its \(d\)-th power within one component. The corresponding congruence is modulo \(L/d\), and the cyclic component character must also be retained. This avoids assuming that a regular level has one component.

Finally, cyclic invariance of both the initial measure and \((\tau,\boldsymbol J)\) gives

\[
\mathbb E\left[L^{-1/2}\sum_r e^{-iqr}\boldsymbol n_r\,middle|\,
\tau,\boldsymbol J\right]=0,\qquad q\ne0.
\tag{29e}
\]

Thus the known conserved spectral-and-spin algebra contributes no nonzero-momentum source projection. The full zero-frequency mass still equals the weight in (28) on \(\ell\cdot\omega+s\Omega=0\); component-label invariants or additional resonances require separate control.

## An evaluated two-spin measure

For \(L=2\), there is no reduced divisor. The total-spin density is \(p_2(j)=j/2\), and

\[
H=-4\kappa\log(j/2),\qquad \Omega=-4\kappa/j.
\]

In the aligned frame, each spin has longitudinal component \(j/2\) and transverse magnitude \(\sqrt{1-j^2/4}\). At the only nonzero momentum \(q=\pi\), the two circular source weights are both \(1-j^2/4\). Therefore

\[
\nu_{2,\pi}
=\int_0^2\frac j2\left(1-\frac{j^2}4\right)
\left[\delta_{4\kappa/j}+\delta_{-4\kappa/j}\right]dj.
\]

Changing variables evaluates the measure completely:

\[
\boxed{
\frac{d\nu_{2,\pi}}{d\lambda}
=\frac{8\kappa^2}{|\lambda|^3}
\left(1-\frac{4\kappa^2}{\lambda^2}\right)
\mathbf1_{\{|\lambda|>2\kappa\}}.
}
\tag{29f}
\]

It integrates to one, is even, and has a logarithmically divergent second moment. Equivalently,

\[
\widehat C_2(\pi,t)
=\int_0^2 j\left(1-\frac{j^2}4\right)
\cos(4\kappa t/j)\,dj,
\qquad
1-\widehat C_2(\pi,t)
\sim8\kappa^2t^2\log(1/|t|)
\]

as \(t\to0\). This finite-ring calculation explicitly includes the axial phase and its spin weight. It is not a thermodynamic or KPZ asymptotic.

## A profile-sensitive limiting target

Set \(\kappa=1\) here to match the selected chain's clock.

For the selected infinite chain, the commuting time group and index shift have a joint spectral measure in the cyclic vector \(\sqrt3n_0^z\). Its index-momentum marginal is uniform, because the initial spins are independent. Disintegration therefore gives probability measures \(\nu_q\), defined for almost every \(q\), whose time characteristic functions are the spin Fourier multipliers. This construction does not require summable or positive real-space correlations.

At wavelength \(N\), the relevant frequency measure is the pushforward

\[
\nu_{p}^{(N)}=(\lambda\mapsto N^{3/2}\lambda)_\#\nu_{p/N}.
\tag{30}
\]

A sufficient momentum-averaged spectral assertion for the index-profile hypothesis in [the conditional reduction](kpz-profile-reduction.md) is, for every smooth compactly supported \(\psi\) and \(z>0\),

\[
\boxed{
\int\psi(p)\int\frac{z}{z^2+\Lambda^2}\,d\nu_p^{(N)}(\Lambda)\,\frac{dp}{2\pi}
\longrightarrow
\int\psi(p)\int_0^\infty e^{-zT}
\widehat f_{\rm KPZ}(bpT^{2/3})\,dT\,\frac{dp}{2\pi}.
}
\tag{31}
\]

Here \(\widehat f(v)=\int e^{-ivu}f(u)\,du\), and the target is the variance-one profile from the input. Spin reversal supplies the even-time symmetry used by the real resolvent. The positive measure and its unit mass give uniform bounds; the exact resolvent criterion converts this family of averaged limits to the required profile topology.

To use (28) for (31), one additionally needs a comparison between finite-ring dynamics and the selected infinite flow. On a ring of length \(L\), replace the momentum integral by the grid sum with \(p_a=2\pi Na/L\), weight \(N/L\), and \(L/N\to\infty\), and replace each frequency in (28) by \(N^{3/2}(\ell\cdot\omega+s\Omega)\). The needed comparison must remain valid for these packet resolvents, whose physical times are of order \(N^{3/2}\). Finite-ring completeness, invariant Liouville volume, and finite-dimensional integrability do not supply that comparison.

Thus the remaining spectral problem is specific: control the joint action distribution, the three families of reconstructed spin weights, and their frequencies in the thermodynamic long-wave limit. The explicit total-spin law removes one measure ambiguity, but neither it nor the spectral curve alone fixes the frequency measure (28) or proves (31).
