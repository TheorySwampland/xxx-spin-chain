# Spin boundary dynamics with residual pressure memory

Date: 2026-10-29. Status: exact identities within smooth Euler GHD and its regulated boundary moments, plus explicitly conditional fluctuation statements. The microscopic stationary KPZ conjecture remains unresolved. No numerical simulation or independent review was performed.

## Result

The large-string boundary can be approached through a finite-index conserved moment, without first assuming a two-field closure. For each string index \(S\), define a state-density moment \(m_S\), its current \(j_S\), and its velocity \(b_S=j_S/m_S\). They obey

\[
\partial_tm_S+\partial_x(m_Sb_S)=0,
\]

\[
\boxed{
(\partial_t+b_S\partial_x)b_S
=\frac1{m_S}\int da\,\rho_a^{\mathrm{tot}}g_{S,a}^{\mathrm{dr}}
(v_a-b_S)^2\partial_xn_a.
}
\tag{1}
\]

The right side is the complete relative-velocity pressure force of the retained occupation hierarchy. Its even-mode residual is explicit and generically cannot be replaced by a function of \(m_S,b_S\). A nonlinear projection gives an exact regulated memory identity for that residual.

At fixed nonzero magnetization, the boundary limit yields the familiar \(j_m=mv_\infty\) and a corresponding equation for \(v_\infty\). At exactly zero field, this limit is singular. The finite-\(S\) scalar boundary charge has a TBA susceptibility tending to \(1/12\), whereas the physical spin component has susceptibility \(1/4\), and the linearized boundary-velocity variance grows as \((8/9)\log S\). Thus this scalar boundary regulator does not by itself supply the missing physical orientation sector.

Time smoothing removes the instantaneous velocity logarithm at a fixed positive field ratio, but not uniformly when that ratio is subsequently sent to zero. These statements specify a boundary and memory problem; they do not imply a logarithmic correction to physical spin transport.

## GHD convention

Use the positive XXX scattering convention and the occupation variables \(n_a\), where \(a=(s,u)\) and \(\int da=\sum_s\int du\). Set

\[
\rho_a=\rho_a^{\mathrm{tot}},\qquad
\rho_{p,a}=n_a\rho_a,\qquad
T^{\mathrm{dr}}=(I+Tn)^{-1}T,
\qquad v_a=\frac{(e_a')^{\mathrm{dr}}}{(p_a')^{\mathrm{dr}}}.
\]

For a smooth solution of Euler GHD,

\[
\partial_tn_a+v_a[n]\partial_xn_a=0,
\qquad
\partial_t\rho_{p,a}+\partial_x(v_a\rho_{p,a})=0.
\tag{2}
\]

These are framework equations. Their use does not assume a microscopic long-time fluctuation theorem. The boundary spin equation is discussed in [De Nardis–Gopalakrishnan–Vasseur, v5, supplementary equations (20)–(32)](https://arxiv.org/html/2212.03696v5). The derivation below keeps the force omitted by the two-mode closure.

## A finite-index boundary charge

The Bethe density relation and dressed-energy relation are

\[
\rho_s=a_s-\sum_jT_{sj}*\rho_{p,j},
\qquad
v_s\rho_s=\frac{e_s'}{2\pi}-\sum_jT_{sj}*(v_j\rho_{p,j}).
\]

Combining them with (2) gives an exact additional continuity equation within GHD,

\[
\partial_t\rho_s+\partial_x(v_s\rho_s)=0.
\tag{3}
\]

Define

\[
m_S=\frac12\int\rho_S(u)\,du,
\qquad
j_S=\frac12\int v_S(u)\rho_S(u)\,du,
\qquad b_S=\frac{j_S}{m_S}.
\tag{4}
\]

The velocity is a state-density-weighted average; no rapidity-independent large-string velocity is assumed at finite \(S\). Since

\[
\int T_{Sj}(u)du=2\min(S,j)-\delta_{Sj},
\qquad \int a_S=1,\qquad \int e_S'=0,
\]

one has

\[
m_S=\frac12-\sum_jg_{S,j}\int\rho_{p,j},
\qquad
j_S=-\sum_jg_{S,j}\int v_j\rho_{p,j},
\qquad
g_{S,j}=\min(S,j)-\frac12\delta_{Sj}.
\tag{5}
\]

Thus \(m_S\) is a fixed conserved GHD charge density, up to its constant offset. It is a scalar quasiparticle charge, not an identification with a microscopic local spin component.

Dressing variation gives

\[
\frac{\delta m_S}{\delta n_a}=-\rho_ag_{S,a}^{\mathrm{dr}},
\qquad
\frac{\delta j_S}{\delta n_a}=-\rho_av_ag_{S,a}^{\mathrm{dr}},
\]

\[
g_{S,a}^{\mathrm{dr}}=\frac12\int du\,T^{\mathrm{dr}}_{S,a}(u,u_a).
\tag{6}
\]

Consequently

\[
\frac{\delta b_S}{\delta n_a}
=\frac{\rho_ag_{S,a}^{\mathrm{dr}}}{m_S}(b_S-v_a).
\tag{7}
\]

Apply \(\partial_t+b_S\partial_x\) to this functional and use (2). Equation (1) follows immediately. This calculation is exact for every finite \(S\) in a smooth GHD state with \(m_S>0\), and retains all occupation modes.

## Boundary limit and orientation

If the first string moment \(\sum_jj\int\rho_{p,j}\) and its current analogue are finite, (5) gives

\[
m_S\longrightarrow m=\frac12-\sum_jj\int\rho_{p,j},
\qquad
j_S\longrightarrow j_m=-\sum_jj\int v_j\rho_{p,j}.
\tag{8}
\]

On the positive-magnetization branch and at fixed nonzero \(m\), define \(b=j_m/m\). When the usual common large-string velocity asymptotic holds, this equals \(v_\infty\). Under bounds allowing the boundary limit through the spatial derivatives and occupation integral, (1) becomes

\[
\partial_tm+\partial_x(mb)=0,
\qquad
(\partial_t+b\partial_x)b
=\frac1m\int da\,\rho_am_a^{\mathrm{dr}}(v_a-b)^2\partial_xn_a.
\tag{9}
\]

The sign of a collinear magnetization is additional information. For a local spin-rotation-covariant GGE with magnetization \(\boldsymbol m=m\boldsymbol\Omega\), the zeroth-gradient Euler current is parallel to \(\boldsymbol m\), so its boundary form is \(\boldsymbol j_m=b\boldsymbol m\). Where \(m>0\), vector continuity then implies

\[
(\partial_t+b\partial_x)\boldsymbol\Omega=0.
\tag{10}
\]

This is an Euler advection law, not a derivation of orientation-gradient dynamics. At \(m=0\), the direction and the quotient \(j_m/m\) are undefined. A boundary or orientation construction is required before taking that limit. The sign-front result in [Piroli et al., equations (35)–(41)](https://arxiv.org/html/1706.00413v2) illustrates the Euler boundary role of the heaviest-string velocity, but its gapped-XXZ partitioning setting does not supply the zero-field XXX gradient theory.

## Why the force is not a scalar pressure closure

The current \(j_m\) is not itself a conserved density of the microscopic Hamiltonian. The same issue is visible directly in GHD. At fixed bare positive charge \(g\), let

\[
\alpha_a[n]=\rho_ag_a^{\mathrm{dr}}v_a^2.
\]

The current evolution is \(\partial_tj_g=\int\alpha_a\partial_xn_a\,da\), with the sign convention of (5). Dressing differentiation yields the exact functional curl

\[
\boxed{
\frac{\delta\alpha_a}{\delta n_b}-
\frac{\delta\alpha_b}{\delta n_a}
=T^{\mathrm{dr}}_{ab}
(\rho_bg_a^{\mathrm{dr}}-\rho_ag_b^{\mathrm{dr}})(v_a-v_b)^2.
}
\tag{11}
\]

It is generically nonzero. Thus the one-form \(\alpha_a,dn_a\) is not the differential of a scalar flux depending on a finite set of thermodynamic moments. In particular a pressure law cannot be inferred merely by naming the right side of (9) a gradient.

After multiplying by the susceptibility normalization factors, the right side of (11) is a relative velocity times the current Hessian derived in [the giant-vertex calculation](giant-vertex.md#derivation-of-the-full-current-hessian). The complete nonlinear vertex therefore controls the nonintegrable pressure force. This links the boundary balance law to an already explicit kernel, rather than to an undetermined phenomenological coefficient.

The explicit \(b\partial_xb\) in (9) is a kinematic material derivative of the velocity ratio. It does not prove that \(b\) is a conserved Gaussian field or that the remaining force closes in \(m,b\). Treating it as the self-current of an autonomous noisy Burgers equation would add those assumptions.

## Exact thermal-gradient response within GHD

Consider a smooth local infinite-temperature thermal family \(e^{2h(x)M}\) with \(h>0\). Initially \(b=0\) by parity, and

\[
\partial_hn_a=-2n_a(1-n_a)m_a^{\mathrm{dr}}.
\]

Define the positive ballistic spin weight

\[
B(h)=\int da\,\rho_an_a(1-n_a)(m_a^{\mathrm{dr}})^2v_a^2.
\tag{12}
\]

Equation (9) gives the complete initial Euler response

\[
\boxed{\partial_tb\big|_{t=0}
=-\frac{2B(h)}{m(h)}\partial_xh,}
\qquad m(h)=\frac12\tanh h.
\tag{13}
\]

This uses the actual magnetic-dilation direction, not the identification of every even mode with magnetization. In terms of \(\partial_xm\), write it as \(-\Lambda(h)m\partial_xm\), where

\[
\Lambda(h)=\frac{2B(h)}{m(h)^2m'(h)}.
\]

The intermediate strings \(1\ll s\ll h^{-1}\) contribute

\[
B_s(h)\sim\frac{2h^2}{9s}.
\]

For example use \(u=sz/2\),
\(\rho_s\sim4/[\pi s^2(1+z^2)^2]\),
\(n_s\sim s^{-2}\),
\(m_s^{\mathrm{dr}}\sim hs^2/3\), and
\(v_s\sim4z/[s(1+z^2)]\).
The elementary integral \(\int z^2(1+z^2)^{-4}dz=\pi/16\) gives the coefficient. The exact finite-field formulas control the fixed-string and \(sh\gtrsim1\) ends, giving

\[
B(h)\sim\frac29h^2\log\frac1h,
\qquad
\Lambda(h)\sim\frac{32}{9}\log\frac1h.
\tag{14}
\]

The linear susceptibility of the velocity ratio is

\[
\chi_b(h)=\frac{B(h)}{m(h)^2}
\sim\frac89\log\frac1h.
\]

With \(\chi_m=m'(h)/2\), the exact projected thermal relation is

\[
\boxed{\Lambda(h)\chi_m(h)=\chi_b(h).}
\tag{15}
\]

This is cyclic normalization of the thermal projection. It does not make the force residual vanish. The logarithms describe an instantaneous thermodynamic tangent and its bare pressure response, not an asymptotic logarithm in the quantum spin profile.

## Explicit even-sector residual

At a homogeneous parity-symmetric state, set

\[
f_a=m_a^{\mathrm{dr}}\sqrt{\rho_an_a(1-n_a)},\qquad
\chi_m=\|f\|_2^2,\qquad B=\|vf\|_2^2.
\]

For susceptibility-normalized occupation perturbations \(U\),

\[
\delta m=-\langle f,U\rangle,\qquad
\delta b=-\frac1m\langle vf,U\rangle.
\]

The complete linearization of the boundary force is

\[
\partial_t\delta b
=-\frac{B}{m\chi_m}\partial_x\delta m
+\frac1m\langle r_h,\partial_xU\rangle,
\]

\[
\boxed{r_h=(v^2-B/\chi_m)f.}
\tag{16}
\]

The residual is orthogonal to \(f\); parity also makes it orthogonal to \(vf\). It is the full even occupation sector left after the two retained moments. Equations (14)–(16) make clear why a diverging instantaneous coefficient cannot be interpreted without the residual dynamics.

## Regulated nonlinear memory equation

The force in (1) also admits a complete nonlinear memory formulation. First impose finite label and spatial regularizations so the smooth Euler flow defines a Liouville operator \(\mathcal L\). Let \(P\) be a specified projection onto functions of the retained fields \(Y=(m_S,b_S)\), for example conditional expectation with respect to a specified invariant regulated fluctuation measure, and let \(Q=1-P\). Define

\[
\mathcal F_S[n]=\frac1{m_S}\int da\,\rho_ag_{S,a}^{\mathrm{dr}}(v_a-b_S)^2\partial_xn_a,
\qquad \mathcal R_S=Q\mathcal F_S.
\]

The mass equation is already retained exactly. Since \(-b_S\partial_xb_S\) is a function of \(Y\), the orthogonal part of \(\mathcal Lb_S\) is precisely \(\mathcal R_S\). Dyson's identity gives

\[
\boxed{
\begin{aligned}
\frac{d}{dt}b_S(t)
={}&\big[-b_S\partial_xb_S+P\mathcal F_S\big](t)
+e^{tQ\mathcal L}\mathcal R_S\\
&+\int_0^t e^{(t-s)\mathcal L}
P\mathcal L e^{sQ\mathcal L}\mathcal R_S\,ds.
\end{aligned}}
\tag{17}
\]

This retains the complete residual memory. The orthogonal force is not assumed white, Gaussian, or independent of the retained fields. Choosing \(P\), evaluating its conditional pressure, and controlling the regulator limit are necessary parts of the problem. In particular the microscopic tracial state has not been identified with a Gaussian occupation-field measure on critical cells.

Equation (17) is an exact identity for the regulated Euler system, not a claimed microscopic Mori equation. It supplies explicit force data for such a projection and shows which memory kernel must be controlled before a two-field reduction can be used.

## Zero-field finite-index boundary response

The regulator (4) can be evaluated directly at exactly zero field. At infinite temperature,

\[
m_S^{(0)}=\frac{S+1}{2S(S+2)},\qquad
\int du\,\rho_jn_j(1-n_j)=\frac1{(j+1)^3}.
\tag{18}
\]

The zero-frequency dressing recurrence has regular and decaying solutions proportional to \(j(j+2)\) and \((j+1)^{-1}\). Their discrete Wronskian is \(-3\). It gives the explicit dressed boundary charge

\[
\boxed{
g_{S,j}^{\mathrm{dr}}=
\frac{(\min(S,j)+1)^2(\max(S,j)+1)}
{3\max(S,j)(\max(S,j)+2)}
-\delta_{Sj}\frac{(S+1)^2}{2S(S+2)}.
}
\tag{19}
\]

This is independent of rapidity at this thermal state. Consequently its scalar TBA susceptibility is

\[
\chi_{m_S}=\sum_{j\geq1}\frac{(g_{S,j}^{\mathrm{dr}})^2}{(j+1)^3}
\longrightarrow\frac1{12}.
\tag{20}
\]

The terms \(j<S\) contribute \(1/18\) in the limit; the \(j>S\) tail contributes \(1/36\); the single diagonal term vanishes. In particular, this scalar charge is not the physical spin component with susceptibility \(1/4\). No identification of \(m_S\) with a block's spin radius or with a local microscopic operator is asserted. The calculation quantifies the failure of that identification if only scalar occupation fluctuations are retained.

For \(j<S\), (19) gives

\[
\frac{g_{S,j}^{\mathrm{dr}}}{m_S^{(0)}}=\frac23(j+1)^2.
\]

The zero-field source integral obeys
\(\int\rho_jn_j(1-n_j)v_j^2du\sim2/j^5\).
Therefore the linear boundary-velocity susceptibility satisfies

\[
\boxed{\chi_{b_S}\sim\frac89\log S.}
\tag{21}
\]

The \(j>S\) tail stays bounded: there the ratio in (19) is \(O(S^3/j)\), and the source integral is \(O(j^{-5})\). Equation (21) is thus an exact-zero-field boundary-regulator statement within TBA, not merely a substitution \(h\sim S^{-1}\) into (14).

## Spacetime-smoothed velocity

The instantaneous norm can be tested against a genuine slow-field definition. At fixed positive magnetic ratio, the linear giant normal-mode expression for the scaled boundary velocity is

\[
\mathcal B(X,T)=-2\int da\,V(a)f_m(a)\Psi(a,X,T),
\qquad f_m=q\sqrt N.
\]

Use linear convection only to calculate this diagnostic covariance, and smear with real Schwartz functions \(g(X)\) and \(w(T)\). Then

\[
\operatorname{Var}\mathcal B[g,w]
=4\int da\,W(a)V(a)^2\mathcal F(V(a)),
\]

\[
\mathcal F(v)=\int\frac{dk}{2\pi}|\widehat g(k)|^2|\widehat w(kv)|^2
\leq C\min(1,|v|^{-1}).
\tag{22}
\]

The large-velocity bound follows by changing variables \(\omega=kv\). Since \(\int W|V|<\infty\), every fixed nonzero smooth time window makes (22) finite. The small-string edge contributes \(O(\varepsilon)\), rather than a logarithm. This defines a finite covariance for a temporally smoothed tangent field; it does not validate a nonlinear Gaussian process.

The order of limits still matters. Let the actual field be \(h_{\rm phys}=\gamma\varepsilon\), while the observation coordinates use \(X=\varepsilon^2x,T=\varepsilon^3t\). The [boundary dilation](zero-field-boundary.md) changes the variance formula to

\[
\operatorname{Var}\mathcal B_\gamma[g,w]
=4\int W(a)V(a)^2\mathcal F(\gamma V(a))\,da.
\tag{23}
\]

For a time filter normalized by \(\int w=1\), \(\mathcal F(0)=\|g\|_2^2\). The velocity-tail calculation then gives

\[
\boxed{
\operatorname{Var}\mathcal B_\gamma[g,w]
\sim\frac89\|g\|_2^2\log\frac1\gamma
\qquad(\gamma\downarrow0).
}
\tag{24}
\]

Thus time averaging removes modes fast relative to a fixed observation window, but it does not uniformly remove the additional slow boundary tower when the physical field is taken below the observation scale. Neither (21) nor (24) is a claim about the existence or distribution of a microscopic velocity operator at zero field.

## Orientation-gradient datum

The occupation boundary law supplies Euler advection, not the missing transverse dynamics. One microscopic matching datum is nevertheless exact. In any inhomogeneous product state with \(\langle\boldsymbol S_x\rangle=\boldsymbol m_x\),

\[
\langle\boldsymbol j_x\rangle_{t=0}
=\boldsymbol m_x\times\boldsymbol m_{x+1}.
\]

For a smooth profile \(\boldsymbol m=S\boldsymbol\Omega\), the continuity equation therefore gives, at the initial instant and to leading gradient order,

\[
\partial_t\boldsymbol\Omega
=-S\boldsymbol\Omega\times\partial_x^2\boldsymbol\Omega
-2(\partial_xS)\boldsymbol\Omega\times\partial_x\boldsymbol\Omega.
\tag{25}
\]

No persistence of product-state factorization is implied. At coherent polarization \(S=1/2\), this reproduces the bare Landau–Lifshitz coefficient \(-1/2\) for the task's positive-exchange Hamiltonian. A weakly polarized mixed state has a different initial coefficient.

[Bulchandani, arXiv:1910.08266v3, equations (11)–(14)](https://arxiv.org/html/1910.08266v3) develops a pseudovacuum orientation proposal using scale separation from quasiparticles, followed by a torsion Burgers reduction. The separation, removal of curvature/dispersion and bath-noise closure are additional assumptions. They do not identify that pseudovacuum direction with the physical mixed-state magnetization in (25).

Even at the assumed Landau–Lifshitz level, the full geometric system retains curvature energy \(E=\kappa^2/2\) and torsion \(\tau\):

\[
\partial_tE+\partial_x(2\lambda E\tau)=0,
\qquad
\partial_t\tau+\partial_x\left[\lambda\left(\tau^2-E-\frac{\kappa_{xx}}\kappa\right)\right]=0.
\tag{26}
\]

Setting \(E=0\) before defining the torsion limit is singular, since torsion requires nonzero curvature. Moreover torsion is a spin-rotation scalar, while a physical spin component transforms as a vector. A reconstruction of the oriented spin covariance is still needed; a scalar torsion equation alone does not identify the target observable.

## Required boundary and time limit

The controlled statements above have different scopes.

1. Equations (1)–(7) hold at finite \(S\) for smooth GHD states. A finite label regularization must retain the physical large-string boundary condition before it is removed.
2. Equations (8)–(9) require \(S\to\infty\) at fixed nonzero local magnetization, with uniform control of the first string moment, current moment, and their spatial derivatives. Dividing by \(m\) is not uniform as \(m\to0\).
3. Equations (18)–(21) instead set the field to zero first and then study the finite-index boundary charge. They expose a scalar susceptibility and a singular velocity tangent, not the physical oriented spin field.
4. A fluctuation limit must specify the projection measure in (17), the retained orientation or branch variable, and the full residual force. Its memory cannot be replaced by instantaneous coefficients solely because the integrated Onsager form is finite.

There is now a concrete microscopic regulator window: [the weak-field transfer bound](weak-field-transfer.md) proves that connected finite-field and zero-field spin correlations agree against Schwartz tests on the \(t^{2/3}\) scale if \(h(t)^2t\to0\). This does not prove finite-field GHD in that window. It shows what a uniform boundary dynamics theorem could target. The usual prescription \(h\asymp t^{-1/3}\) does not satisfy this established transfer condition.

The next substantive calculation is the oriented boundary-force memory in this uniform weak-field or direct zero-field limit. Equations (1), (11), (16), and (17) specify its deterministic source; equations (20)–(25) specify nontrivial static and short-time constraints. A proof that this memory produces the Prähofer–Spohn two-point function, or a controlled different profile, is still missing.
