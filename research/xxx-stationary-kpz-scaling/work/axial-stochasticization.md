# The axial projection of the integrable spin vertex

Date: 2026-10-29. Status: exact conditional kernel, two-step correlation discrepancy, and a strong freezing estimate, not independently reviewed. No numerical computation was performed.

The rational two-spin map underlying the integrable classical circuit has a positive conditional kernel on the two axial magnetizations. Replacing every vertex by this kernel nevertheless changes the physical spin two-point function. A discrepancy appears after only two applications of one vertex, and the resulting stochastic brickwork circuit freezes on the Hamiltonian time scale.

This excludes the natural stochasticization obtained by averaging over independent uniform azimuthal angles at every vertex. It does not exclude a different positive intertwining with additional phase variables, a nonlocal duality, or a separately established scaling limit.

## The exact vertex and its continuous-time convention

For two unit vectors \(n,m\), set \(x=(1+n\cdot m)/2\). The near-identity rational vertex is

\[
\boxed{
\Phi_h(n,m)=(n',m'),\qquad
n'=\frac{x n+h^2m+h\,n\times m}{x+h^2},
\qquad m'=n+m-n'.
}
\tag{1}
\]

This is equation (1) of [Krajnik–Prosen, *Kardar–Parisi–Zhang physics in integrable rotationally symmetric dynamics on discrete space-time lattice*](https://arxiv.org/pdf/1909.03799). That paper constructs its symplectic brickwork circuit, proves its set-theoretic Yang–Baxter relation, and derives the continuous-time logarithmic spin chain in equation (21). Its evidence for the KPZ profile is numerical; the algebraic vertex identity is the input used here.

The equal-radius version of [the carrier refactorization](orientation-refactorization.md) gives (1) after exchanging the two output slots and setting \(h=-\tau/(2\xi)\), where \(\tau\) is the difference of carrier rapidities. In particular \(\Phi_0=I\), \(\Phi_h^{-1}=\Phi_{-h}\), and \(\Phi_h\) preserves the product of uniform sphere measures.

For a non-antipodal pair,

\[
\left.\partial_h n'\right|_{h=0}
=\frac{n\times m}{x}
=\frac{2n\times m}{1+n\cdot m}.
\tag{2}
\]

One even-bond and one odd-bond layer therefore give, with one full period assigned time \(h\), the vector field

\[
\partial_t n_j
=2n_j\times
\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_j\cdot n_{j-1}}
\right].
\tag{3}
\]

For the inherited chain with coefficient \(1/\xi\), its time \(\tau\) corresponds to \(t=\tau/(2\xi)\). The freezing result below is unchanged by this constant clock conversion.

## Positive axial kernel and its first moment

Fix an axis and write \(z=n_z\), \(w=m_z\). Under the product sphere law, \(z,w\) are independent uniform variables on \([-1,1]\), and their azimuthal angles are independent uniform circles. Let \(P\) denote conditional expectation onto \((z,w)\), and let \(U_hF=F\circ\Phi_h\) on the full two-spin probability space. Define

\[
K_h=P U_h P
\tag{4}
\]

as an operator on axial functions. It is a positive, constant-preserving Markov contraction and preserves \(dz\,dw/4\).

The reflection \((n_x,n_y,n_z)\mapsto(n_x,-n_y,n_z)\), applied to both spins, reverses the cross product in (1). It leaves every axial function unchanged and conjugates \(U_h\) to \(U_{-h}=U_h^*\). Therefore

\[
\boxed{K_h^*=K_{-h}=K_h.}
\tag{5}
\]

Conditional on \((z,w)\), let \(\phi\) be the relative azimuth and put

\[
a=\frac{1+zw}{2},\qquad
b=\frac{\sqrt{(1-z^2)(1-w^2)}}2,
\qquad x=a+b\cos\phi.
\]

The axial cross product is odd in \(\phi\), while the denominator in (1) is even. Thus its conditional average vanishes exactly. The elementary circle integral gives

\[
\mathbb E\left[\frac1{x+h^2}\,\middle|\,z,w\right]
=\frac1{D_h(z,w)},
\]

\[
D_h(z,w)=
\sqrt{\frac{(z+w)^2}{4}+h^2(1+zw)+h^4}.
\tag{6}
\]

Consequently

\[
\boxed{
K_hz=z+b_h(z,w),\qquad
b_h(z,w)=\frac{h^2(w-z)}{D_h(z,w)},
\qquad K_hw=w-b_h(z,w).
}
\tag{7}
\]

The full Hamiltonian tangent in (2) depends on the relative azimuth and is nonzero. Its axial conditional average is zero. Formula (7) quantifies what remains when that phase is discarded; this is not a claim that the full axial observable is dynamically constant.

## Exact one-vertex displacement

The two terms in

\[
n'-n=\frac{h^2(m-n)+h\,n\times m}{x+h^2}
\]

are orthogonal. Since \(|m-n|^2=4(1-x)\) and \(|n\times m|^2=4x(1-x)\),

\[
|n'-n|^2=\frac{4h^2(1-x)}{x+h^2}.
\tag{8}
\]

For independent uniform spins, \(x\) is uniform on \([0,1]\). Rotation covariance distributes (8) equally among the three components, giving

\[
\boxed{
\mathbb E[(n_z'-n_z)^2]
=\frac43h^2
\left[(1+h^2)\log(1+h^{-2})-1\right].
}
\tag{9}
\]

The logarithm reflects the antipodal region. The estimate is exact for every nonzero real \(h\).

## A two-step failure of the Markov projection

Take the physical linear spin observable \(f(n,m)=n_z\). Repeated application of the same full vertex retains the original azimuthal information. It is a rotation about the conserved sum \(n+m\), with

\[
\cos\vartheta=\frac{x-h^2}{x+h^2},
\qquad \sin^2\vartheta=\frac{4h^2x}{(x+h^2)^2}.
\]

The part of \(n\) perpendicular to that sum has squared length \(1-x\). Therefore, after two full vertices,

\[
|n^{(2)}-n|^2
=2(1-x)(1-\cos2\vartheta)
=\frac{16h^2x(1-x)}{(x+h^2)^2}.
\]

Put \(a_h=h^2\), \(L_h=\log(1+h^{-2})\). Since

\[
\int_0^1\frac{x(1-x)}{(x+a_h)^2}\,dx
=(1+2a_h)L_h-2,
\]

the exact full two-step return is

\[
\boxed{
\langle f,U_h^2f\rangle
=\frac13-\frac83a_h\left[(1+2a_h)L_h-2\right].
}
\tag{10}
\]

If the phases are resampled after the first vertex, the return instead equals \(\langle f,K_h^2f\rangle=\|K_hf\|_2^2\), by (5). Equation (9) implies

\[
\langle f,b_h\rangle
=-\frac23a_h\left[(1+a_h)L_h-1\right],
\]

so

\[
\boxed{
\langle f,K_h^2f\rangle
=\frac13-\frac43a_h\left[(1+a_h)L_h-1\right]
+\|b_h\|_2^2.
}
\tag{11}
\]

Subtracting gives

\[
\boxed{
\langle f,U_h^2f\rangle-\langle f,K_h^2f\rangle
=-\frac43a_h\left[(1+3a_h)L_h-3\right]-\|b_h\|_2^2.
}
\tag{12}
\]

This is strictly negative for all sufficiently small nonzero \(h\). The next estimate gives \(\|b_h\|_2^2=O(|h|^3)\); hence the discrepancy is asymptotic to

\[
-\frac83h^2\log(1/|h|).
\tag{13}
\]

Thus \(PU_h^2P\ne(PU_hP)^2\), already on a linear physical-spin two-point test. The stationary axial process is not the Markov chain defined by its one-step conditional kernel. This is an explicit failure of the natural positive intertwining, not an inference from a missing proof.

## Strong estimate on smooth axial functions

Let \(F\in C^2([-1,1]^2)\). Since \(z'+w'=z+w\), Taylor expansion along \((z'-z,w'-w)=(\Delta,-\Delta)\) gives

\[
F(z',w')-F(z,w)
=(\partial_z-\partial_w)F(z,w)\Delta
+O(\|F\|_{C^2}\Delta^2).
\]

Equations (6)–(8) imply

\[
|\mathbb E[\Delta\mid z,w]|
\leq\frac{2h^2}{D_h(z,w)},
\qquad
\mathbb E[\Delta^2\mid z,w]
\leq\frac{4h^2}{D_h(z,w)}.
\]

Therefore \(|K_hF-F|\leq C_Fh^2/D_h\). Set

\[
u=(z+w)/2,\qquad v=(z-w)/2.
\]

The integration domain is \(|u|+|v|\leq1\), the measure is \(du\,dv/2\), and

\[
D_h^2=(1+h^2)u^2+h^2(1-v^2)+h^4.
\]

Extending the \(u\) integration to the real line gives, for \(0<|h|\leq1\),

\[
\int\frac{dz\,dw}{4D_h(z,w)^2}
\leq\frac{\pi}{2|h|\sqrt{1+h^2}}
\int_{-1}^1\frac{dv}{\sqrt{1-v^2+h^2}}
\leq\frac{\pi^2}{2|h|}.
\]

We obtain the uniform strong bound

\[
\boxed{\|K_hF-F\|_2\leq C_F|h|^{3/2}.}
\tag{14}
\]

In particular the axial stochasticized derivative \((K_h-I)F/h\) converges strongly to zero, despite the nonzero full Hamiltonian derivative. The estimate includes the singular antipodal region instead of removing it.

## Freezing of the stochastic brickwork circuit

On the axial product probability space \([-1,1]^{\mathbb Z}\), let \(K_h^{\rm even}\) and \(K_h^{\rm odd}\) apply the independent two-site kernels (4) on the respective disjoint bonds. Define one Markov period

\[
M_h=K_h^{\rm odd}K_h^{\rm even}.
\]

For a bounded smooth cylinder \(F\), only finitely many gates in either layer act nontrivially. Gates in one layer commute. Telescoping their product, using contraction and (14) with the other cylinder coordinates as parameters, gives

\[
\|K_h^{\rm even}F-F\|_2+
\|K_h^{\rm odd}F-F\|_2\leq C_F|h|^{3/2}.
\]

The same estimate holds for \(M_h-I\). Another telescoping identity now yields

\[
\boxed{
\sup_{0\leq t\leq T}
\|M_h^{\lfloor t/h\rfloor}F-F\|_2
\leq C_F T\sqrt h\longrightarrow0,
\qquad h\downarrow0.
}
\tag{15}
\]

Bounded smooth cylinders are dense, and all operators are contractions. Thus (15) extends to every axial \(L^2\) observable, without retaining its explicit rate. The Markov circuit converges strongly to the identity on the same clock on which the phase-retaining circuit has tangent (3).

For a finite periodic chain, the deterministic circuit converges to (3) by ordinary finite-dimensional consistency and stability. The exact logarithmic Hamiltonian keeps a finite-energy orbit a positive distance from antipodal edges; on its finite-time neighborhood the vector field and vertex expansion are smooth. Pointwise convergence for such initial states extends to bounded-observable \(L^2\) convergence under the product measure. The limiting flow is nontrivial: the axial derivative in (2), or the sum of two such derivatives in (3), is nonzero on an open set of spin configurations. Its zero phase average does not make the random observable itself constant.

No infinite-volume deterministic-circuit convergence is needed for either the exact two-step discrepancy (12) or the stochastic freezing theorem (15). A different time acceleration of the stochastic circuit could produce a different process, but would require a new comparison with the inherited Hamiltonian chain.

## Consequence for a stochastic vertex route

The Yang–Baxter map supplies a genuine positive one-step kernel after axial phase averaging. Its product-state invariance is also exact. Neither fact supplies an intertwining through successive vertices: the phase retained by the deterministic map changes even the next linear spin return.

The obstruction here concerns the physical spin vertex and its repeated axial conditional kernel. It is distinct from the scalar workload reductions discussed in the Brownian queue route. A viable stochastic representation would need an additional state or a different observable-level identity preserving the phase memory exhibited in (12). The stationary KPZ profile of the inherited logarithmic chain remains undetermined.
