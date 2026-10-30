# The centered rapidity-current response

Date: 2026-10-29. Status: analytic two-sphere semigroup calculation and singular-label limit, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Centering the rapidity transformation removes the current's exact common-cut pairing, but does not remove its separated spatial response. The disappearing common-cut value is a boundary layer of width \(\xi^2\).

Let \(\Omega=\mathcal T_{\xi,0}W\), and write

\[
n=N_{\xi,0}(W),\qquad m=N_{\xi,0}(\Omega),\qquad
Z=\left.\partial_yN_{\xi,y}(W)\right|_0.
\]

The centered current and its singular physical normalization are

\[
J_{\mathrm{out}}(\Omega)=-2\xi Z(W),
\qquad K_{\mathrm{out},\xi}=-\frac{J_{\mathrm{out}}}{2\xi^2}.
\]

For a fixed retained output carrier \(M=N_{\eta,v}(\Omega)\), with \(\eta>0\) and \(D=\eta^2+v^2\), put

\[
C_\xi^{\alpha\beta}(t)
=\mathbb E[K_{\mathrm{out},\xi}^\alpha(0)M^\beta(t)].
\]

The backward spatial coordinate increases with \(t\). Then

\[
C_\xi^{\alpha\beta}(t)=0\qquad(t\leq0),
\]

while

\[
\boxed{
C_\xi^{\alpha\beta}(t)
\longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D^2}
e^{-t/D}\mathbf1_{t>0}
\quad\hbox{in }L^1(dt).
}
\tag{1}
\]

Consequently the spatial derivative of the limiting kernel retains the full contact. In coordinates where the current is at \(u\) and the retained carrier is at \(w\),

\[
\boxed{
\partial_u\mathbb E[K_{\mathrm{out},\xi}^\alpha(u)M^\beta(w)]
\Longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D^2}
\left[D^{-1}e^{-(w-u)/D}\mathbf1_{u<w}
-\delta(u-w)\right].
}
\tag{2}
\]

Thus the \(3/4\) fundamental-spin correction in [the weak physical-current comparison](weak-current-form.md) continues to match the spatially tested pair kernel, including its contact. The exact centered common-cut zero cannot by itself be used to reject that spatial weak comparison. Neither result identifies a finite physical-time process.

## Coincident-label identity and exact cut orthogonality

The coincident-label limit of [orientation refactorization](orientation-refactorization.md) gives

\[
m=\frac{(1-\xi^2|Z|^2)n+2\xi Z\times n}
{1+\xi^2|Z|^2}.
\]

Equivalently,

\[
\boxed{
Z=\frac{n\times m}{\xi(1+n\cdot m)},\qquad
J_{\mathrm{out}}=-\frac{2n\times m}{1+n\cdot m}.
}
\tag{3}
\]

The antipodal exceptional set has probability zero. The current is integrable, with moments below two, as established in the stationary tangent calculation.

Burke factorization makes \(n(0)\) uniform and independent of the entire output past, whereas \(m(0)\) and every output carrier at a nonpositive coordinate are measurable from that past. The conditional azimuthal integral of (3) is zero. Therefore

\[
\boxed{
\mathbb E[J_{\mathrm{out}}(0)\mid\mathcal F^{\Omega}_0]=0.
}
\tag{4}
\]

This proves the exact vanishing for \(t\leq0\), including the common cut. It does not control future output carriers, whose defining input interval overlaps the future information in \(n(0)\).

## Conditional current for one retained carrier

At the cut, \(n\) is independent of the pair \((m,M)\). The latter pair is driven by the same output noise. Put

\[
A=\xi\eta,\qquad B=\xi^2+D,\qquad r=\frac{2A}{B}<1.
\]

The strict inequality holds for distinct carrier labels; for the small-\(\xi\) limit the retained positive label is automatically separated. Conditional on \(M\), the density of \(m\) relative to uniform sphere measure is

\[
\rho_r(m\cdot M)=\frac{1-r^2}{(1-r\,m\cdot M)^2}.
\]

The logarithmic potential identity

\[
\int\log(1+n\cdot m)\rho_r(m\cdot M)d\omega(m)
=\log(1+r\,n\cdot M)+\text{constant}
\tag{5}
\]

evaluates the conditional current exactly. To verify (5), apply the sphere Laplacian in \(n\). Distributionally,
\(\Delta_n\log(1+n\cdot m)d\omega(n)
=\delta_{-m}-d\omega(n)\).
Both sides of (5) therefore have Laplacian
\(\rho_r(-n\cdot M)-1\); their difference is constant on the sphere.

The current in (3) is minus twice the rotational derivative of this potential. Hence

\[
\boxed{
\mathbb E[J_{\mathrm{out}}\mid n,M]
=-\frac{4\xi\eta(n\times M)}{B+2A,n\cdot M},
}
\tag{6}
\]

and

\[
\boxed{
k_\xi(n,M):=mathbb E[K_{\mathrm{out},\xi}\mid n,M]
=\frac{2\eta(n\times M)}{\xi(B+2A,n\cdot M)}.
}
\tag{7}
\]

For small \(\xi\), its denominator is uniformly bounded away from zero. Thus \(k_\xi\) is bounded by \(C/\xi\), and its mean over uniform \(n\) is zero for every fixed \(M\). The initial heavy-tailed same-label current has been reduced to a regular two-sphere function for this retained-label pairing.

## Exact product-cut generator

Under the original input noise \(W\), the pair \((n,M)\) is Markov. Define

\[
O_n=2nn^{\mathsf T}-I,
\qquad V(M)=\frac{\eta P_M+vR_M}{D}.
\]

The input/output equations give

\[
dn=\frac{P_n}{\xi}dW-\frac n{\xi^2}dt,
\]

\[
dM=V(M)O_ndW+
\left[\frac2\xi V(M)n-\frac MD\right]dt.
\tag{8}
\]

Its invariant measure is the product \(d\omega(n)d\omega(M)\), by the exact cut factorization. Write

\[
G_b^n=\nabla n_b\cdot\nabla_n,
\qquad \mathbb V_b=V_b(M)\cdot\nabla_M,
\qquad (G_b^n)^*=2n_b-G_b^n.
\]

Then the generator is

\[
\boxed{
L_\xi=\frac{A_0}{\xi^2}+\frac{B_0}{\xi}+C_0,
\qquad
A_0=\frac12\Delta_n,
\quad B_0=\sum_b(G_b^n)^*\mathbb V_b,
\quad C_0=\frac1{2D}\Delta_M.
}
\tag{9}
\]

Projection \(P\) onto the uniform fast-spin average satisfies

\[
PL_\xi=C_0P
\tag{10}
\]

exactly, because \(P(G_b^n)^*=0\).

Future evolution of \(M\) depends on the past only through \((n,M)\), so (6) can be used before propagating. This gives the exact finite-\(\xi\) response and resolvent representation

\[
\boxed{
C_\xi^{\alpha\beta}(t)
=\langle k_\xi^\alpha,e^{tL_\xi}M^\beta\rangle_{\omega\otimes\omega},
\qquad t>0,
}
\tag{11}
\]

\[
\boxed{
\int_0^\infty e^{-zt}C_\xi^{\alpha\beta}(t)dt
=\langle k_\xi^\alpha,(z-L_\xi)^{-1}M^\beta\rangle,
\qquad\operatorname{Re}z>0.
}
\tag{12}
\]

This is a spatial two-sphere resolvent. It is not the physical-time spin resolvent. A finite sum of exponentials is not assumed for the exact kernel.

## Controlled initial layer

The singular response can be expanded without assuming a uniform spectral gap on the entire fast-mean-zero subspace. Let \(f(M)\) be smooth and put \(f_t=e^{tC_0}f\). Define fast-mean-zero correctors by

\[
g_1(t)=2n_b\mathbb V_b f_t,
\qquad
g_2(t)=2(n_bn_c-\delta_{bc}/3)\mathbb V_b\mathbb V_c f_t.
\]

They obey

\[
A_0g_1=-B_0f_t,\qquad A_0g_2=-B_0g_1.
\]

The second identity uses
\(B_0g_1=6(n_bn_c-\delta_{bc}/3)\mathbb V_b\mathbb V_c f_t\).
Choose the third corrector

\[
g_3=A_0^{-1}(\partial_tg_1-C_0g_1-B_0g_2),
\tag{13}
\]

where the inverse is on nonzero fast harmonics. The right side has zero fast mean and involves only finitely many fast harmonics. The bulk approximation

\[
f_t+\xi g_1(t)+\xi^2g_2(t)+\xi^3g_3(t)
\]

has residual \(O_T(\xi^2)\) in \(\partial_t-L_\xi\). Subtract

\[
e^{tA_0/\xi^2}
[\xi g_1(0)+\xi^2g_2(0)+\xi^3g_3(0)]
\]

to match the initial condition exactly. The leading residual of this initial layer has size \(O(1)e^{-t/\xi^2}\), whose time integral is \(O(\xi^2)\). The remaining layer terms are smaller. Markov contraction in the supremum norm and Duhamel's formula therefore prove

\[
\boxed{
e^{tL_\xi}f
=f_t+2\xi n_b\mathbb V_b f_t
-2\xi e^{-t/\xi^2}n_b\mathbb V_bf
+O_T(\xi^2),
\quad0\leq t\leq T.
}
\tag{14}
\]

For \(f=M^\beta\), every bulk corrector is proportional to \(e^{-t/D}\). Its residual is integrable over \([0,\infty)\), so the state error in (14) is bounded by \(C\xi^2\) uniformly for all \(t\geq0\).

Pairing with (7) costs only \(O(\xi^{-1})\). The fast-constant term \(f_t\) vanishes exactly by the conditional mean-zero property of \(k_\xi\). Rotation covariance evaluates the remaining coefficient. Let

\[
q=\frac{B}{2A},\qquad
m(\xi,\eta,v)=q-(q^2-1)\operatorname{arccoth}q.
\]

Using uniform \(n\cdot M\) under the product cut,

\[
\frac12\int_{-1}^1\frac{1-z^2}{B+2Az}dz
=\frac{m(\xi,\eta,v)}{2A}.
\]

Consequently

\[
\boxed{
C_\xi^{\alpha\beta}(t)
=\delta_{\alpha\beta}a_\xi
\left(e^{-t/D}-e^{-t/\xi^2}\right)+O(\xi),
}
\tag{15}
\]

\[
a_\xi=\frac{2v\,m(\xi,\eta,v)}{3\xi D}
=\frac{8\eta v}{9D^2}+O(\xi^2).
\tag{16}
\]

The error in (15) is uniform for \(t\geq0\). This is an asymptotic expansion, not an exact two-exponential formula. It displays the initial layer required to reconcile the exact value zero at the cut with the nonzero limiting future tail.

## Uniform integrable decay

A coupling argument strengthens the convergence to global \(L^1\). The inverse Darboux map expresses the original same-input slow carrier \(p=N_{\eta,v}(W)\) in terms of the product-cut variables:

\[
\boxed{
p=
\frac{(D-\xi^2)M
+2\xi(\xi\,n\cdot M+\eta)n
+2\xi v(n\times M)}
{B+2\xi\eta\,n\cdot M}.
}
\tag{17}
\]

For small \(\xi\), this map is uniformly Lipschitz in \(M\) and has Lipschitz constant \(O(\xi)\) in \(n\). Its forward inverse has the same bounds, with the roles of \(p\) and \(M\) exchanged.

Start two product-cut states at \((n,M)\) and \((n',M)\), and convert them to original pairs \((n,p)\), \((n',p')\). Then \(|p-p'|\leq C\xi|n-n'|\). Driving both original pairs by the same input and using synchronous contraction gives

\[
\mathbb E|n_t-n_t'|
\leq e^{-t/(2\xi^2)}|n-n'|,
\]

\[
\mathbb E|p_t-p_t'|
\leq C\xi e^{-\kappa t}|n-n'|,
\qquad\kappa=\frac{\eta^2}{2D^2}>0.
\]

Returning to the output carrier gives, for Lipschitz \(f\),

\[
|e^{tL_\xi}f(n,M)-e^{tL_\xi}f(n',M)|
\leq C\xi\|f\|_{\mathrm{Lip}}
\left(e^{-t/(2\xi^2)}+e^{-\kappa t}\right)|n-n'|.
\tag{18}
\]

Average over \(n'\) and use the zero fast mean of \(k_\xi\). Its \(L^1\) norm is \(O(\xi^{-1})\), so (11) obeys

\[
\boxed{
|C_\xi^{\alpha\beta}(t)|
\leq C\left(e^{-t/(2\xi^2)}+e^{-\kappa t}\right),
\qquad t>0.
}
\tag{19}
\]

For \(\xi\) in a sufficiently small fixed interval, the right side has an integrable upper bound independent of \(\xi\). Combining (15)–(16) with dominated convergence proves (1). In particular,

\[
\boxed{
\int_0^\infty e^{-zt}C_\xi^{\alpha\beta}(t)dt
\longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D^2}\frac1{z+D^{-1}},
\qquad\operatorname{Re}z\geq0.
}
\tag{20}
\]

Distributional differentiation is continuous under this \(L^1\) convergence and proves (2). No derivative estimate on the error in (15) is needed.

## Physical scope

The raw and centered tangent currents have different exact common-cut pairings. After the singular small-label limit, however, their spatially tested one-carrier kernels agree. The centered zero is accounted for by a narrow initial layer and does not remove the contact in the differentiated distribution.

Multiplication by the fundamental Casimir factor \(3/4\) converts (1)–(2) to the exact microscopic Pauli-current pair form. This is a static spatial weak comparison. The semigroup and resolvent in (11)–(12) propagate the spatial two-sphere process, not Hamiltonian time. They do not establish a physical-time generator, interchange the microscopic and continuum time limits, or determine the stationary KPZ profile.

There is a precise initial-generator consequence for the constructed centered group. Its unclocked noise velocity is \(\partial_uJ_{\mathrm{out}}\). Under the clock \(-3/(8\xi^2)\), this becomes \((3/4)\partial_uK_{\mathrm{out},\xi}\). Thus its initial packet pairing with the retained carrier converges to

\[
\delta_{\alpha\beta}\frac{2\eta v}{3D^2}
\left[D^{-1}e^{-(w-u)/D}\mathbf1_{u<w}-\delta(u-w)\right],
\]

which is exactly the microscopic Pauli continuity kernel. This matches an initial bilinear generator form, including its contact. It does not prove convergence of the regularized time curve to the microscopic physical-time curve.
