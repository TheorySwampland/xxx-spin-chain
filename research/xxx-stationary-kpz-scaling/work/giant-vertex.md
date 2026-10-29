# Giant-string current vertex

Date: 2026-10-29. Status: analytical current-Hessian calculation within TBA/GHD, not independently reviewed. No numerical computation was performed. The microscopic stationary KPZ conjecture remains unresolved.

## Result

The full giant hierarchy supplies a specific symmetric quadratic spin-current kernel,

\[
\boxed{
\mathcal V_m(a,b)=
\mathcal T(a,b)\sqrt{N(a)N(b)}
[V(a)-V(b)]
\left[\frac{q(a)}{r(a)}-\frac{q(b)}{r(b)}\right].
}
\tag{1}
\]

Here $a=(\xi,y)$, and $r,N,q,V,\mathcal T$ are the explicit thermal giant data in [the measure](giant-string-measure.md) and [the diffusion calculation](giant-diffusion.md). This is a current Hessian in conserved, susceptibility-normalized coordinates; it is not an assumed two-field flux.

The kernel has three useful properties.

* It vanishes on every equal-velocity pair. Quadratic resonances on compact regular label sets satisfy a null condition.
* Its square divided by relative speed is exactly the full spin Onsager integrand.
* Its projection onto the physical spin mode develops a logarithmically divergent odd-current norm at the small-string edge. A normalized spin/current two-mode projection consequently has a cutoff-dependent, divergent mixed vertex.

These statements identify actual nonlinear information beyond boost covariance. They do not establish a closed equation with the Prähofer–Spohn profile. In particular, the singular vertex concerns a thermodynamic Taylor expansion, not a proof of a logarithmic correction in the quantum spin correlation.

## Coordinate and charge convention

At finite field, let $a=(s,u)$ and $\int da=\sum_s\int du$. Write

\[
\rho_a=\rho_a^{\rm tot},\qquad
\gamma_a=\rho_an_a(1-n_a),\qquad
c_a=\frac{n_a(1-n_a)}{\rho_a}.
\]

Use the positive XXX scattering convention $D=(I+Tn)^{-1}$ and $T^{\rm dr}=DT$. For a fixed bare conserved charge $h_i$, the standard TBA/GHD equation of state gives

\[
\frac{\delta q_i}{\delta n_a}=\rho_a h_{i,a}^{\rm dr},
\qquad
\frac{\delta j_i}{\delta n_a}=\rho_av_a h_{i,a}^{\rm dr}.
\tag{2}
\]

The current and density formulae underlying (2) are given, for example, in [Doyon–Yoshimura, SciPost Physics 2, 014, equations (12)–(15)](https://scipost.org/SciPostPhys.2.2.014). The derivation below uses these hydrodynamic equations of state, not a microscopic fluctuating-limit theorem.

For spin, use the dressed-charge orientation $h_{m,a}^{\rm dr}=m_a^{\rm dr}>0$ at positive field. Reversing to the opposite physical magnetization orientation multiplies the charge and its current by an overall minus sign. All covariance, squared-vertex, and divergence statements below are invariant under that choice.

Occupation perturbations are linear normal modes, but they are not themselves fixed linear combinations of conserved densities beyond first order. To compute a current Hessian, this distinction matters. On finite label regularizations, choose conserved normal coordinates $U_a$ whose dressed charge vectors at the reference state are

\[
h_{U_a}^{\rm dr}(b)=\frac{\delta(a-b)}{\sqrt{\gamma_a}}.
\]

Then $\delta U_a=\delta n_a/\sqrt{c_a}$ to first order, their susceptibility matrix is the identity, and the linear flux matrix is multiplication by $v_a$. Smooth test-function bases may replace the delta notation. The continuum formula below is read first on compact label tests.

## Derivation of the full current Hessian

Dressing differentiation gives

\[
\frac{\delta\rho_a}{\delta n_b}=-T^{\rm dr}_{ab}\rho_b,\qquad
\frac{\delta h_{i,a}^{\rm dr}}{\delta n_b}
=-T^{\rm dr}_{ab}h_{i,b}^{\rm dr},
\]

\[
\frac{\delta v_a}{\delta n_b}
=T^{\rm dr}_{ab}\frac{\rho_b}{\rho_a}(v_a-v_b).
\tag{3}
\]

Consequently,

\[
\frac{\delta^2q_i}{\delta n_a\delta n_b}
=-T^{\rm dr}_{ab}
(\rho_bh_{i,a}^{\rm dr}+\rho_ah_{i,b}^{\rm dr}),
\]

\[
\frac{\delta^2j_i}{\delta n_a\delta n_b}
=-T^{\rm dr}_{ab}
(\rho_bv_bh_{i,a}^{\rm dr}+\rho_av_ah_{i,b}^{\rm dr}).
\tag{4}
\]

Converting from occupations to conserved normal coordinates subtracts the density Hessian multiplied by the linear flux. For the current of $U_a$, the resulting Hessian is

\[
H^a_{bc}
=\delta_{ab}\,T^{\rm dr}_{ac}
\frac{\sqrt{\gamma_c}}{\rho_a}(v_a-v_c)
+\delta_{ac}\,T^{\rm dr}_{ab}
\frac{\sqrt{\gamma_b}}{\rho_a}(v_a-v_b).
\tag{5}
\]

Thus the self-coupling $H^a_{aa}$ is zero. More generally every surviving coefficient contains a velocity difference. This is the linearly degenerate structure of the complete Euler hierarchy.

At the reference state, a physical charge has normal-mode coefficient
$f_i(a)=\sqrt{\gamma_a}h_{i,a}^{\rm dr}$. Contracting (5) with this coefficient gives its current Hessian

\[
\boxed{
H^i_{ab}
=T^{\rm dr}_{ab}\sqrt{\gamma_a\gamma_b}
(v_a-v_b)
\left(
\frac{h_{i,a}^{\rm dr}}{\rho_a}
-\frac{h_{i,b}^{\rm dr}}{\rho_b}
\right).
}
\tag{6}
\]

The convention is

\[
j_i=j_i^{(0)}+\int f_i(a)v_aU_a\,da
+\frac12\int H^i_{ab}U_aU_b\,da\,db+\cdots.
\]

In particular, (6) includes the nonlinear coordinate correction absent from a direct Hessian with respect to occupations.

## Giant limit

Set $\xi=(s+1)h$, $y=hu$, and use

\[
\rho_a\sim h^2r(a),\qquad
\gamma_a\sim h^4N(a),\qquad
m_a^{\rm dr}\sim h^{-1}q(a),\qquad
v_a\sim hV(a).
\]

Each label integral has scale $h^{-2}$. Equation (6) gives

\[
h^{-2}H^m_{ab}\longrightarrow\mathcal V_m(a,b),
\]

with (1). The physical spin susceptibility vector is

\[
f_m(a)=q(a)\sqrt{N(a)},\qquad
\|f_m\|_2^2=\int W(a)\,da=\frac14.
\tag{7}
\]

On the critical space-time scale, a formal susceptibility-normalized occupation field would have $U_a=h^2\Psi(a)$. Then the linear and quadratic spin currents are both of order $h^2$:

\[
h^{-2}\delta j_m
=\int V(a)f_m(a)\Psi(a)\,da
+\frac12\int\mathcal V_m(a,b)\Psi(a)\Psi(b)\,da\,db+\cdots.
\tag{8}
\]

Equation (8) is a scaling of Taylor coefficients. It is not a claim that the critical field is Gaussian or that higher Taylor terms can be dropped. The [critical-cell calculation](critical-cell-fluctuation.md) gives a direct reason that these extra assumptions require proof.

The kernel is symmetric under $a\leftrightarrow b$ and odd under simultaneous rapidity reflection. It is invariant under $V\mapsto V+b_0$, because only velocity differences occur. Its equal-velocity null condition therefore survives the common-frame transformation proved in [the nonthermal boost](nonthermal-boost.md). These properties do not determine a two-field coupling.

## Magnetic-dilation identity

The thermal field direction produces explicit contractions of the kernel. Let

\[
\bar n(\xi)=\operatorname{csch}^2\xi,\qquad
q(\xi)=\xi\coth\xi-1,\qquad
N=\bar n r,\qquad
\mathsf D=\xi\partial_\xi+y\partial_y.
\]

A relative field change $h\mapsto(1+\epsilon)h$, at fixed microscopic $s,u$, gives the continuum occupation direction

\[
\delta\mathfrak n=-2\bar n q\,\epsilon.
\tag{9}
\]

Differentiating the dressed momentum, dressed spin, and velocity in that direction gives

\[
\mathcal T[qN]=r+\frac12\mathsf Dr,
\]

\[
\boxed{
\mathcal T[\bar n q^2]
=\frac12(\xi q'-q)
=\frac12\left(1-\xi^2\operatorname{csch}^2\xi\right),
}
\]

\[
\mathcal T[qN(V_b-V_a)](a)
=\frac{r(a)}2\left(V(a)+\mathsf DV(a)\right).
\tag{10}
\]

For example, $\partial_hn_s=-2n_s(1-n_s)m_s^{\rm dr}$ and dressing differentiation yield the second identity; the continuum derivative of $h^{-1}q((s+1)h)$ is $h^{-2}(\xi q'-q)$. These are nontrivial integral identities for the screened kernel.

A related nonlinear identity is

\[
\boxed{
(\mathsf D_a+\mathsf D_b)\mathcal T(a,b)
=2\int\mathcal T(a,c)\bar n(c)q(c)\mathcal T(c,b)\,dc.
}
\tag{11}
\]

It follows from $\delta T^{\rm dr}=-T^{\rm dr}\delta nT^{\rm dr}$ and the same field dilation. Since $\bar n q>0$ and the kernel is nonnegative, simultaneous label dilation increases the dressed kernel. This is a dressing constraint distinct from the external-frame boost.

## Explicit spin-to-odd vertex

Contracting (1) with the physical spin vector and using (10) gives

\[
\boxed{
(\mathcal V_m f_m)(a)
=\sqrt{N(a)}
\left[
B(a)-\frac12\mathsf D(qV)(a)
\right],
\qquad
B=\mathcal T[\bar n q^2V].
}
\tag{12}
\]

This is an actual projected quadratic current vertex, with no arbitrary choice of an odd field. It is odd in rapidity.

The remaining convolution is reducible to a one-dimensional Green integral. Define

\[
\ell(\xi)=\frac{\xi}{2}\sqrt{\frac{q(\xi)+2}{q(\xi)}},
\qquad
V(\xi,y)=\frac{2y}{y^2+\xi^2/4}
-\frac{y}{y^2+\ell(\xi)^2}.
\]

With $\widehat f(k)=\int e^{-iky}f(y)\,dy$ and $\kappa=|k|/2$,

\[
\boxed{
\widehat B(\xi,k)
=-2i\pi\operatorname{sgn}(k)
\int_0^\infty G_\kappa(\xi,\xi')
\bar n(\xi')q(\xi')^2
\left[
2e^{-\kappa\xi'}-e^{-2\kappa\ell(\xi')}
\right]d\xi'.
}
\tag{13}
\]

Here

\[
G_\kappa=
\left(-\partial_\xi^2+2\operatorname{csch}^2\xi+\kappa^2\right)^{-1}
\]

has the regular boundary condition at zero and the decaying one at infinity. The representation $\widehat{\mathcal T}=2G_\kappa$ is derived in [the diffusion note](giant-diffusion.md). Equation (13) is absolutely convergent for $k\ne0$ and has the corresponding odd distributional zero-frequency limit.

Thus the full spin-to-odd vertex is specified by elementary functions and a one-dimensional Green integral, rather than an unspecified phenomenological constant.

## Singular current-mode projection

Let

\[
J(a)=V(a)f_m(a).
\]

This is the natural linear spin-current direction in the susceptibility Hilbert space. It is not square integrable at the small-string edge.

To quantify the divergence, put $y=\xi z/2$. The explicit thermal formulas give

\[
\int_{\mathbb R}W(\xi,y)V(\xi,y)^2\,dy
\sim\frac{2}{9\xi}
\qquad(\xi\downarrow0).
\tag{14}
\]

One direct verification uses

\[
\begin{aligned}
\xi\int WV^2\,dy
={}&\frac{4q^2\operatorname{csch}^2\xi}{\pi\xi^2}
\int_{\mathbb R}
\frac{z^2[q(1+z^2)+4]^2}
{(1+z^2)^4[q(1+z^2)+2]}\,dz.
\end{aligned}
\]

The ratio $(x+4)^2/(x+2)$ is at most $x+8$, so dominated convergence applies. Since $\int_{\mathbb R}z^2(1+z^2)^{-4}dz=\pi/16$, the limit is $2/9$.

Equation (12) determines the singularity of the projected nonlinear vertex itself. The source $S=\bar n q^2V$ obeys

\[
\sup_y|S(\xi,y)|\leq C\xi\quad(\xi<1),
\]

and decays exponentially at large $\xi$. Positivity and

\[
\int\mathcal T(\xi,y;\xi',y')\,dy'
=2q(\min(\xi,\xi'))\coth(\max(\xi,\xi'))
\]

then give $\sup_y|B(\xi,y)|=O(\xi^2)$. Therefore $\sqrt N B$ is square integrable at zero, because $\int N\,dy\sim\xi^{-3}$.

Also $q=\xi^2/3+O(\xi^4)$, $\ell\to\sqrt{3/2}$, and

\[
\mathsf D(qV)-qV
=(\xi q'-2q)V+q(\mathsf DV+V),
\]

\[
\mathsf DV+V
=-\frac{2y\ell(\ell-\xi\ell')}{(y^2+\ell^2)^2}.
\]

The first coefficient is $O(\xi^4)$ and the second displayed function is uniformly bounded for small $\xi$. Equations (14) and $\int W\,dy=O(\xi)$ show that $\sqrt N[\mathsf D(qV)-qV]$ is square integrable at zero. Hence

\[
\boxed{
\mathcal V_m f_m=-\frac12J+R,\qquad
R\in L^2(\{0<\xi<\epsilon\}\times\mathbb R)
}
\tag{15}
\]

for fixed sufficiently small $\epsilon$.

Let $J_\delta=J\,1_{\{\delta<\xi<\epsilon\}}$ and $\beta_\delta=\|J_\delta\|_2$. Then

\[
\beta_\delta^2
=\frac29\log(1/\delta)+o(\log(1/\delta)),
\]

\[
\int_{\delta<\xi<\epsilon}
|\mathcal V_m f_m|^2\,da
=\frac1{18}\log(1/\delta)+o(\log(1/\delta)).
\tag{16}
\]

The normalized physical spin direction is $e_m=2f_m$. The cutoff odd-current direction is $e_{\phi,\delta}=J_\delta/\beta_\delta$. Their mixed current coefficient is

\[
\boxed{
\langle e_{\phi,\delta},\mathcal V_m e_m\rangle
=-\beta_\delta+O(1).
}
\tag{17}
\]

Its magnitude diverges as $\sqrt{(2/9)\log(1/\delta)}$. Reversing the odd-field orientation reverses the sign. A fixed finite coefficient is therefore not obtained by this natural normalized two-mode projection. Other projections can have different finite coefficients; (17) does not rule out every effective two-field description.

For a fixed compact target $a$, the same singular mechanism is visible directly:

\[
\mathcal V_m(a,b)\sim-2f_m(a)J(b),
\qquad b=(\xi,\xi z/2),\quad \xi\downarrow0
\]

for bounded $z$. Thus the full quadratic current kernel is not Hilbert–Schmidt. This is a property of the instantaneous current vertex, not of an already resummed memory kernel.

## Relation to diffusion and pair memory

Despite that divergence, the velocity-weighted pair kernel is well behaved:

\[
\boxed{
\mathcal L_{mm}
=\frac12\int da\,db\,
\frac{\mathcal V_m(a,b)^2}{|V(a)-V(b)|}.
}
\tag{18}
\]

The integrand is defined by continuity as zero on equal-velocity pairs. Equation (18) is exactly the full spin Onsager form in the diffusion note. The global bound in [the spin-diffusion resolvent, Form-domain consequence](spin-diffusion-resolvent.md) proves $\mathcal L_{mm}<\infty$. Thus $\mathcal V_m/\sqrt{|V(a)-V(b)|}$ is Hilbert–Schmidt, although $\mathcal V_m$ is not.

The extra relative-speed denominator has a concrete dynamical meaning in a controlled auxiliary calculation. Impose label cutoffs and let independent Gaussian linear Euler modes have covariance

\[
\langle\Psi_a(x,t)\Psi_b(0,0)\rangle
=\delta(a-b)c_\ell(x-V_at),
\]

where $c_\ell$ is an even smooth positive-definite spatial covariance with integral one. For the Wick-ordered quadratic current
$j_m^{(2)}=\frac12\int\mathcal V_m(a,b):\Psi_a\Psi_b:\,da\,db$,
Wick's rule gives

\[
C_2(k,t)=\frac12\int da\,db\,\mathcal V_m(a,b)^2
e^{-ik(V_a+V_b)t/2}
\int dX\,e^{-ikX}
c_\ell(X-\Delta Vt/2)c_\ell(X+\Delta Vt/2).
\tag{19}
\]

At zero external momentum, integrating over all time gives

\[
\int_{\mathbb R}C_2(0,t)\,dt
=\frac12\int da\,db\,
\frac{\mathcal V_m(a,b)^2}{|\Delta V|}
=\mathcal L_{mm}.
\tag{20}
\]

This follows by changing variables from time to the relative displacement; the spatial overlap has integral one. A one-sided Kubo integral has the corresponding factor of two convention.

Equation (19) is an explicit pair-current memory candidate with the actual TBA vertex. It is exact for the stated Gaussian linear-Euler surrogate, not for the microscopic chain or the full nonlinear giant dynamics. In particular, replacing its projected pair evolution by free streaming discards interactions with all higher sectors. Adding independent noise with covariance (18) to a hierarchy already retaining those scattering fluctuations can also double count them, as discussed in [the diffusion note](giant-diffusion.md#noise-in-the-full-nonlinear-hierarchy).

A profile calculation needs the joint momentum-frequency projected propagator of this pair current, with the correct invariant fluctuation law. Its zero-frequency integral (20) alone cannot determine the Prähofer–Spohn profile. The null condition and the singular norm show why replacing the hierarchy by one scalar power-law memory is not controlled.

## Comparison with the proposed odd field

The two-mode reduction in [De Nardis–Gopalakrishnan–Vasseur v5, main equations (3), (6), and (7)](https://arxiv.org/html/2212.03696v5) uses the same giant-occupation weight for magnetization and its velocity moment, with an extra factor of the rescaled quasiparticle velocity in the latter. If its magnetization functional is identified with the physical spin susceptibility vector, applying the same diagonal susceptibility whitening to both functionals makes that odd direction proportional to $Vf_m=J$, up to convention-dependent prefactors. Under that identification, (14) exposes a nonuniform normalization of the odd mode.

This is a conditional comparison. The published variables and their susceptibility rescalings must be matched to the present finite-field-then-giant limit before equating the functionals. In particular, a fixed-string zero-field dressed-spin derivative is not automatically the finite-$\xi$ function $q(\xi)$, and the physical magnetization source changes giant dressing nonlinearly on a critical cell. No claim here identifies the paper's full stochastic odd field with the cutoff mode in (17).

The safe conclusion is the one proved directly: the natural physical spin-current projection has a logarithmically divergent norm and the actual current-Hessian contraction is (12). Any reduction using that projection needs a cutoff-dependent normalization or a different collective field construction.

There is a further order-of-limits restriction. [The zero-field boundary calculation](zero-field-boundary.md) separates the observation scale $\varepsilon$ from the actual field $\gamma\varepsilon$. Its spin vector $f_\gamma=\gamma f_m(\gamma\xi,\gamma y)$ has fixed norm but tends weakly to zero on the finite-label space as $\gamma\to0$. The current vertex correspondingly obeys

\[
\mathcal V_{m,\gamma}(a,b)
=\gamma^2\mathcal V_m(\gamma a,\gamma b).
\tag{21}
\]

Thus the finite-field giant vertex and its singular projection do not by themselves describe the exactly zero-field spin sector. The boundary or orientation information carrying the physical spin susceptibility must also be retained. Setting the fixed-label dressed spin to zero, or importing the finite-ratio cutoff divergence directly into the original time scaling, would both change the problem.

## Remaining profile problem

The available nonlinear information is now explicit: the current kernel (1), magnetic-dilation identities (10)–(11), the full physical-spin contraction (12)–(13), the singular projection (15)–(17), and its finite integrated pair weight (18). These provide concrete matching conditions for a nonlinear resummation.

They do not select the exact KPZ profile. The remaining work is to construct the critical invariant giant-state law, evolve the full projected current sector with controlled errors, and evaluate its joint momentum-frequency memory in the spin channel. The [collective static law](giant-static-law.md) and [critical-cell constraint](critical-cell-fluctuation.md) must be retained in that construction. Boost covariance can be checked, but the external-frame counterfamily still prevents using it alone to fix a two-field self-coupling.

No conclusion about the truth of the original microscopic limit is inferred from a cutoff vertex divergence or from the auxiliary Gaussian pair calculation.
