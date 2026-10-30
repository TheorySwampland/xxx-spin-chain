# A commuting boundary-spin transformation

Date: 2026-10-29. Status: analytic operator-algebra and local intertwining result, not independently reviewed. No numerical computation was performed.

The output spins in [the boundary-spin algebra](boundary-spin-algebra.md) form another exact spin chain. Their map is a trace-preserving automorphism of the full-chain tracial von Neumann algebra. Its restriction to a right half-chain is a proper endomorphism whose relative commutant is exactly the embedded auxiliary spin algebra. Different auxiliary spins and rapidities give commuting transformations, and each commutes with physical XXX time evolution.

These statements follow from finite unitary trains, auxiliary-spin absorption, and the rational RLL identity. They do not identify the spin dynamics with a Markov chain. The static overlap of an output spin with the physical one-spin sector is explicit, but that sector is not invariant under the transformation or the physical dynamics.

## Common finite-train limit

Fix $s\geq1/2$, $a=s+1/2$, real $\lambda$, and $D=a^2+\lambda^2$. With an external spin-$s$ auxiliary factor, set

\[
U_x=\frac{\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}}{\sqrt D},
\qquad W_{l,R}=U_lU_{l+1}\cdots U_R.
\]

Let $\mathcal M$ be the full-chain tracial von Neumann algebra. For a local physical operator $A$, the finite map

\[
\alpha_{l,R}(A)=W_{l,R}^\dagger(A\otimes I)W_{l,R}
\tag{1}
\]

is a trace-preserving $*$-homomorphism into $\mathcal M\otimes M_{2s+1}$. If $l$ lies to the left of the support of $A$, it has no further effect: the corresponding initial unitary factors cancel because $A$ commutes with them.

The auxiliary absorption proved in the boundary-spin note gives a limit independent of the external auxiliary factor,

\[
\boxed{
\alpha_{l,R}(A)\longrightarrow\theta_{s,\lambda}(A)\otimes I
\quad\text{in tracial }L^2,
}
\tag{2}
\]

as $R\to\infty$. For one physical spin,

\[
\theta_{s,\lambda}(S_x^\alpha)
=\widetilde S_x^\alpha
=\mathscr U_x^\dagger S_x^\alpha\mathscr U_x,
\qquad
\mathscr U_x=\frac{\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}}{\sqrt D}.
\tag{3}
\]

For several sites the same finite train supplies the joint limit. Uniform operator bounds let multiplication pass through (2). Therefore

\[
[\widetilde S_x^\alpha,\widetilde S_y^\beta]
=i\delta_{xy}\epsilon_{\alpha\beta\gamma}\widetilde S_x^\gamma,
\qquad
\sum_\alpha(\widetilde S_x^\alpha)^2=\frac34I,
\]

\[
\tau\left(\prod_{x\in F}f_x(\widetilde{\boldsymbol S}_x)\right)
=\prod_{x\in F}\operatorname{tr}_{1/2}f_x(\boldsymbol S)
\tag{4}
\]

for finite sets of distinct sites and local spin polynomials. In particular, the output spins at different sites commute and have the full product tracial state.

The resulting $*$-homomorphism preserves trace and is isometric in $L^2$. Approximating a bounded physical operator by its finite-interval conditional expectations extends it to a normal trace-preserving endomorphism of $\mathcal M$. The same construction commutes with lattice translations and global spin rotations. Local inputs have bounded exponentially decaying $L^2$ tails at fixed $(s,\lambda)$; operator-norm locality is not claimed.

## Exact half-chain tensor decomposition

For a fixed left boundary $l$, finite-train commutation passes to the limit and gives

\[
[B_l^\alpha,\theta_{s,\lambda}(A)]=0
\qquad(A\in\mathcal M_{[l,\infty)}).
\tag{5}
\]

Moreover the joint trace factors between the embedded spin-$s$ algebra and every finite collection of output spins. Thus the commuting algebras are in their product tracial state.

They generate the entire physical half-chain. To see this constructively, use preservation of the scalar product under the local unitary:

\[
2\boldsymbol S_x\cdot\boldsymbol B_{x+1}
=2\widetilde{\boldsymbol S}_x\cdot\boldsymbol B_x.
\]

Consequently the same unitary in (3) can also be written in the output variables,

\[
V_x:=\frac{\frac12+i\lambda+
2\widetilde{\boldsymbol S}_x\cdot\boldsymbol B_x}{\sqrt D}
=\mathscr U_x,
\]

and the inverse local exchange is

\[
\boxed{
\boldsymbol S_x=V_x\widetilde{\boldsymbol S}_xV_x^\dagger,
\qquad
\boldsymbol B_{x+1}=V_x\boldsymbol B_xV_x^\dagger.
}
\tag{6}
\]

Starting with $B_l$ and the output spins at $l,l+1,\ldots$, equation (6) reconstructs every physical spin in the half-chain. Therefore

\[
\boxed{
\mathcal M_{[l,\infty)}
\cong\iota_{s,\lambda;l}(M_{2s+1})
\ \overline\otimes\
\theta_{s,\lambda}(\mathcal M_{[l,\infty)}).
}
\tag{7}
\]

The tensor factors commute and have the product trace. Since the output half-chain is a factor, its relative commutant in the physical half-chain is exactly $\iota_{s,\lambda;l}(M_{2s+1})$. Thus the half-chain endomorphism is not onto for $s\geq1/2$. This conclusion requires no identification of the boundary spin with a local physical block.

## Full-chain inverse

The full-chain statement is different and can be proved rather than assumed. Let $\mathsf R$ reflect the physical lattice. Since

\[
U_x(s,-\lambda)=U_x(s,\lambda)^\dagger,
\]

the inverse finite conjugations

\[
\alpha_{l,R}^{-1}(A)=W_{l,R}(A\otimes I)W_{l,R}^\dagger
\]

converge, as $l\to-\infty$, to the reflected left-tail construction

\[
\beta_{s,\lambda}
=\mathsf R\theta_{s,-\lambda}\mathsf R.
\tag{8}
\]

For a fixed local $A$, factors strictly to the right of its support cancel in the inverse train, just as factors to the left cancel in (1). The existence and auxiliary independence of this limit are the same absorption statement applied to the reflected chain and rapidity $-\lambda$.

Take intervals tending to both infinities. Both finite conjugations are $L^2$ isometries; their limits on local physical operators therefore extend to every fixed physical $L^2$ operator. For example,

\[
\begin{aligned}
\|\alpha_{l,R}^{-1}(\theta(A))-A\|_2
&=\|\theta(A)-\alpha_{l,R}(A)\|_2
\longrightarrow0,\\
\alpha_{l,R}^{-1}(\theta(A))
&\longrightarrow\beta(\theta(A)).
\end{aligned}
\]

The same argument in the opposite order gives

\[
\boxed{
\theta_{s,\lambda}^{-1}
=\mathsf R\theta_{s,-\lambda}\mathsf R.
}
\tag{9}
\]

Thus $\theta$ is an automorphism of the full-chain tracial algebra, even though its right-half-chain restriction has the extra boundary tensor factor (7). This is not an assertion of an automorphism of the norm-completed quasilocal spin algebra.

## Commuting transformations from RLL

The finite rational RLL identity can be established directly for the normalized unitary Lax matrices. For auxiliary spins $s,t$, let $J$ be their coupled total spin and set $\zeta=\lambda-\mu$. Define

\[
R_{st}(\zeta)=\sum_{J=|s-t|}^{s+t}r_J(\zeta)P_J,
\qquad
r_J(\zeta)=\prod_{u=J+1}^{s+t}\frac{\zeta+iu}{\zeta-iu}.
\tag{10}
\]

Products advance in unit steps; the highest-spin product is empty. For real $\zeta$, all eigenvalues have modulus one, including their continuous values at zero. Thus $R_{st}$ is unitary.

To check the intertwining, put $\boldsymbol D=\boldsymbol S_a-\boldsymbol S_b$ and $\boldsymbol C=\boldsymbol S_a\times\boldsymbol S_b$. The physical-vector part of the product of two Lax matrices is
$z_b\boldsymbol S_a+z_a\boldsymbol S_b+i\boldsymbol C$; reversing their order changes the cross-product sign. Since $[J^2,\boldsymbol D]=4i\boldsymbol C$, its $J\leftrightarrow J+1$ blocks require precisely

\[
\frac{r_{J+1}(\zeta)}{r_J(\zeta)}
=\frac{\zeta-i(J+1)}{\zeta+i(J+1)}.
\]

The diagonal blocks commute automatically. Hence

\[
\boxed{
R_{st}(\lambda-\mu)U_{x,a}(s,\lambda)U_{x,b}(t,\mu)
=U_{x,b}(t,\mu)U_{x,a}(s,\lambda)R_{st}(\lambda-\mu).
}
\tag{11}
\]

This is the local rational intertwiner underlying the commuting transfer construction of [Ilievski–Medenjak–Prosen, equations (3)–(5)](https://arxiv.org/html/1506.05049v2); here its finite unitary form is enough.

Multiplying (11) along a finite physical interval gives the corresponding train identity. The two orders of conjugating a physical $A$ differ only by conjugation with the fixed auxiliary $R_{st}$. Their infinite-train limits are independent of both external auxiliary factors. The remaining auxiliary conjugation therefore disappears, proving

\[
\boxed{
\theta_{s,\lambda}\theta_{t,\mu}
=\theta_{t,\mu}\theta_{s,\lambda}.
}
\tag{12}
\]

The common-cutoff composition limit is justified by $L^2$ isometry: first replace the inner finite-train output by its fixed physical limit, then apply convergence of the outer train on that physical $L^2$ vector. No finite periodic transfer-matrix inverse or unproved auxiliary gap is needed for this step.

## Exact Hamiltonian intertwining

For the task's $h_x=\boldsymbol S_x\cdot\boldsymbol S_{x+1}$ and canonical charge density

\[
q_x=\frac aD\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1},
\]

the finite Sutherland calculation in [the dynamics note](boundary-transform-dynamics.md) gives the local operator identity

\[
\boxed{
\theta_{s,\lambda}(h_x)
=h_x+\frac{q_{x+1}-q_x}{2a}.
}
\tag{13}
\]

Thus a finite interval Hamiltonian changes only by its two bounded boundary densities. On the full chain, summing the commutator against a fixed local input and using the exponential $L^2$ tails gives

\[
\delta\theta(A)=\theta\delta(A),\qquad \delta=i[H,\cdot].
\]

The domain and closure argument is recorded in the linked note. In particular,

\[
\boxed{\theta_{s,\lambda}\alpha_t=\alpha_t\theta_{s,\lambda}.}
\tag{14}
\]

On a right half-chain starting at $l$, the same identity instead leaves the bounded boundary perturbation $-q_l/(2a)$; this boundary term must not be discarded when stating half-chain time evolution.

Since $\theta$ preserves trace, transformed spins have exactly the original dynamical two-point function:

\[
\boxed{
\tau(\widetilde S_x^z(t)\widetilde S_y^z)
=\tau(S_x^z(t)S_y^z).
}
\tag{15}
\]

Together with the local exchange law,
$\widetilde{\boldsymbol S}_x-\boldsymbol S_x=\boldsymbol B_{x+1}-\boldsymbol B_x$,
the two continuity equations also give the exact boundary-spin height relation

\[
\delta\boldsymbol B_x
=\boldsymbol j_{x-1}-\theta(\boldsymbol j_{x-1}).
\tag{16}
\]

The proof that the possible spatially constant term vanishes uses translation ergodicity and zero spin-vector expectation, as explained in the dynamics note. Equation (16) is a physical-time identity, not a stochastic equation.

## Static cross kernel

Put $\chi_s=s(s+1)/3$ and $r=1-D^{-1}$. The finite auxiliary channel

\[
E(X)=\operatorname{tr}_{1/2}(U^\dagger XU)
\]

is scalar on auxiliary irreducible tensor rank $j$, with eigenvalue

\[
1-\frac{j(j+1)}{2D}.
\tag{17}
\]

In particular $E(S^\alpha)=rS^\alpha$. Conditional expectation onto a tail obeys, for $x<y$,

\[
\mathbb E_{[y,\infty)}\iota_x(X)
=\iota_y(E^{y-x}X).
\tag{18}
\]

This gives the exact static kernels

\[
\tau(B_x^\alpha B_y^\beta)
=\delta_{\alpha\beta}\chi_s r^{|x-y|},
\qquad
\tau(B_x^\alpha S_y^\beta)
=\delta_{\alpha\beta}\frac{\chi_s}{D}r^{y-x}\mathbf1_{y\geq x}.
\tag{19}
\]

The second formula can be obtained at the first site from total physical–auxiliary spin conservation, and then propagated by the vector eigenvalue $r$. Combining it with the exchange law gives, for $n=y-x$,

\[
\boxed{
\tau(\widetilde S_x^\alpha S_y^\beta)
=\delta_{\alpha\beta}
\begin{cases}
0,&n<0,\\
\frac14-\frac{\chi_s}{D},&n=0,\\
\frac{\chi_s}{D^2}r^{n-1},&n\geq1.
\end{cases}
}
\tag{20}
\]

In the Fourier convention $K(k)=\sum_xe^{-ikx}\tau(\widetilde S_x^zS_0^z)$,

\[
\boxed{
4K(k)=1+\frac{4\chi_s}{D}\frac{e^{ik}-1}{1-r e^{ik}}.
}
\tag{21}
\]

The sum of the static cross kernel is $1/4$, in agreement with the telescoping exchange law. Its coefficients are cross correlations of two operator families, not transition probabilities; for example the on-site term can be negative at large $s$ and sufficiently small $\lambda$.

## Why the cross kernel does not close the dynamics

Let $P$ project onto the translation span of the physical single-site spins in the tracial operator Hilbert space. Equation (21) computes the compression $P\theta P$. It does not say that $\theta$ preserves this subspace. Its remaining component contains higher Pauli weights, and physical Heisenberg evolution can return those components to the spin sector.

Consequently commutation (14) and the static symbol (21) do not imply that the mixed temporal correlation is the static multiplier times the original structure factor. Nor may successive transformations be replaced by powers of their compressed one-spin symbols. Such replacements would require an invariant subspace or a separate dynamical closure.

A valid comparison follows directly from the exact exchange law. In a translation fiber,

\[
\boxed{
\|\widetilde S^z(k)-S^z(k)\|^2
=4\sin^2(k/2)
\frac{\chi_s(1-r^2)}{1-2r\cos k+r^2}.
}
\tag{22}
\]

Since the physical spin vector has norm $1/2$ and time evolution is unitary, half the square root of (22) bounds the difference between mixed and original temporal covariances, uniformly in time. It vanishes as $k\to0$ at fixed $s,\lambda$. On $\lambda=a$ and $k\asymp a^{-2}$ it generally remains of order one, so this comparison alone does not identify the critical profile.

## Rapidity flow generated by the transfer charge

The transformation also has a precise differential relation to the transfer charges. At fixed auxiliary spin, it is continuously differentiable in local tracial $L^2$ as a function of real $\lambda$, and

\[
\boxed{
\partial_\lambda\theta_{s,\lambda}(A)
=-i[X_s(\lambda),\theta_{s,\lambda}(A)]
=-\frac i a[Q_{a,\lambda},\theta_{s,\lambda}(A)].
}
\tag{22a}
\]

The extensive charge commutator is defined by its convergent density sum in the tracial generator domain. For a local input supported in $[u,v]$, every density anchored strictly to the left of $u$ commutes with its transformed output, by the boundary commutant (5); the remaining right tail is controlled in $L^2$.

The finite identity behind (22a) is

\[
U_x^\dagger\partial_\lambda U_x
=\frac iD\left(\frac12+\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}\right),
\]

\[
-iW_{u,R}^\dagger\partial_\lambda W_{u,R}
=\frac{R-u+1}{2D}I
+\sum_{x=u}^R U_{x+1:R}^\dagger
\frac{\boldsymbol\sigma_x\cdot\boldsymbol S_{\rm aux}}D
U_{x+1:R}.
\tag{22b}
\]

The normalized auxiliary trace of the centered expression is exactly the interval transfer charge. Each summand becomes its canonical density after auxiliary absorption. The dynamics note proves compact-uniform convergence of the finite derivatives by splitting the sum into a region far from the right boundary and a region far from the fixed input. In the first region auxiliary decoupling controls the error; in the second the transformed input's $L^2$ tail controls the commutator. This justifies differentiation of the infinite-train limit.

Moreover $\theta_{s,\lambda}(A)\to A$ in operator norm for each fixed local $A$ as $|\lambda|\to\infty$, directly from (3) and $\|B_x\|\leq s$. Thus the construction gives a tracial realization of a commuting spectral-parameter flow generated by the transfer charges. Its parameter is not physical time, except for the special tangent below. No finite-volume transfer-matrix logarithm or inverse is being silently substituted for this limiting construction.

## Shift point and infinitesimal physical time

At $s=1/2$, $a=1$, and $\lambda=0$, the local unitary is the physical–auxiliary swap. The boundary spin is then exactly $B_x=S_x$, and

\[
\boxed{\theta_{1/2,0}(S_x)=S_{x+1}.}
\tag{23}
\]

The first rapidity derivative is also local. At zero rapidity, differentiating the finite train gives the right generator $\sum_{x=l}^{R-1}P_{x,x+1}$ plus one far-boundary auxiliary swap. For a fixed local observable the boundary term disappears in the limit. Since $P_{x,x+1}=2h_x+I/2$,

\[
\boxed{
\left.\partial_\lambda\theta_{1/2,\lambda}(A)\right|_{\lambda=0}
=-2\delta\,\theta_{1/2,0}(A).
}
\tag{24}
\]

Thus the shift-normalized commuting family has physical-time tangent $-2\delta$. The static one-spin compression has no corresponding linear term after removing the shift, just as the physical spin autocorrelation has zero first time derivative. Coherent higher-weight contributions are essential already at the next order.

## Scope

The result supplies an exact commuting spatial transformation, a full-chain inverse, a half-chain boundary tensor factor, local Hamiltonian intertwining, and explicit static overlap kernels. It uses the infinite-chain tracial algebra and finite-spin $L^2$ tail estimates, with the thermodynamic limit taken first.

It does not equate the finite-volume transfer matrix with a unitary physical propagator, and it does not assume an operator-norm-local inverse. More importantly, its exact identities retain the higher-operator sector. Determining how that sector contributes in the joint large-spin, long-time, and small-momentum limit remains necessary to prove or disprove the stationary KPZ two-point statement.
