# A measure-preserving periodic Bäcklund branch

Date: 2026-10-30. Status: finite-ring analytic theorem, not independently reviewed outside this exploration. No numerical computation was performed.

For every nonzero real rapidity displacement, the smaller-modulus monodromy eigenline defines an almost-everywhere invertible symplectic Bäcklund map on a finite product of spin spheres. Consequently this branch preserves the independent uniform spin law. Its inverse uses the **larger-modulus eigenline of the output monodromy**, with the opposite Bloch-vector convention. At equal carrier radii, its zero-displacement limit is the one-site shift.

This closes the finite-periodic branch's measure-preservation premise. It does not identify thermodynamic limits of finite-ring Hamiltonian flows with the infinite flow selected by the Gaussian-noise construction.

## Convention

Fix a ring of length \(N\geq1\), physical radius \(\xi>0\), and probe parameters \(\eta>0\), \(h\in\mathbb R\setminus\{0\}\). Set

\[
z=h+i\eta,\qquad
p_j=\xi n_j,\qquad n_j\in S^2,
\]

\[
L_j(w)=wI+i p_j\cdot\sigma,
\qquad
P(w)=L_{N-1}(w)\cdots L_0(w).
\tag{1}
\]

Indices are periodic. A line in \(\mathbb C^2\) has Bloch vector \(a\in S^2\) when its orthogonal projector is \((I+a\cdot\sigma)/2\).

The radius-\(r\) sphere carries the Poisson bracket

\[
\{p_\alpha,p_\beta\}=\epsilon_{\alpha\beta\gamma}p_\gamma.
\]

Its symplectic area form, evaluated on tangent vectors \(u,v\), is

\[
\omega_r(u,v)=\frac{p\cdot(u\times v)}{r^2}.
\tag{2}
\]

Its total mass is \(4\pi r\), so its normalized volume is the uniform sphere probability. On the unit-spin variables the form is \(\xi n\cdot(u\times v)\), consistent with the bracket \(\{n_\alpha,n_\beta\}=\xi^{-1}\epsilon_{\alpha\beta\gamma}n_\gamma\).

Let \(U_z\) denote the open set of ring configurations for which \(P(z)\) has eigenvalues \(\lambda_s,\lambda_u\) satisfying

\[
|\lambda_s|<|\lambda_u|.
\tag{3}
\]

Because \(h\ne0\), the number \(d=z^2+\xi^2\) is nonzero, and every \(L_j(z)\) is invertible. Select the \(\lambda_s\) eigenline and give it Bloch vector \(-M_0\). Define the remaining carrier directions by projective transport:

\[
[-M_{j+1}]=L_j(z)[-M_j].
\tag{4}
\]

The eigenline condition gives \(M_N=M_0\). The proposed map is

\[
\boxed{
\mathcal B_z(n)_j=n_j'
=n_j+\frac\eta\xi(M_{j+1}-M_j).
}
\tag{5}
\]

## Local refactorization and its symplectic form

The local algebra is the two-sphere map proved in [the orientation refactorization note](orientation-refactorization.md#explicit-two-sphere-map). Here its first label is \((\xi,0)\), its second label is \((\eta,h)\), and \(\tau=-h\ne0\). For vectors \(p,q\) of these radii, set \(S=p+q\) and

\[
p'=
\frac{(\tau^2-|S|^2)p+2(p\cdot S)S+2\tau p\times q}
{\tau^2+|S|^2},
\qquad b=S-p'.
\tag{6}
\]

This is a smooth globally invertible map \((p,q)\mapsto(p',b)\), with \(|p'|=\xi\), \(|b|=\eta\). Both vectors rotate about the fixed vector \(S\), through the angle determined by

\[
\cos\vartheta=\frac{\tau^2-|S|^2}{\tau^2+|S|^2},
\qquad
\sin\vartheta=-\frac{2\tau|S|}{\tau^2+|S|^2}.
\tag{7}
\]

For completeness, its canonical property does not follow merely from its preservation of ordinary volume. On the product sphere bracket, use the Hamiltonian

\[
H_\tau(r)
=-2r\arctan(r/\tau)+\tau\log(1+r^2/\tau^2),
\qquad r=|p+q|.
\tag{8}
\]

It is smooth in \(r^2\) at zero and satisfies \(H_\tau'(r)=-2\arctan(r/\tau)\). Its time-one Hamiltonian flow rotates \(p,q\) about \(S\) with exactly (7). Thus, as a differential-form identity on its graph,

\[
\boxed{
\omega_\xi(p)+\omega_\eta(q)
=\omega_\xi(p')+\omega_\eta(b).
}
\tag{9}
\]

Writing

\[
D_b(w)=(w-h)I+i b\cdot\sigma,
\]

the same map satisfies

\[
D_q(w)L_p(w)=L_{p'}(w)D_b(w).
\tag{10}
\]

The coefficient of \(w\) gives \(p+q=p'+b\). The constant vector coefficient gives \((\tau I+C_S)p'=(\tau I-C_S)p\), where \(C_Sv=S\times v\). Solving this equation with \(p'\cdot S=p\cdot S\) gives (6), and direct coefficient comparison proves (10).

For the companion arrangement with given \(p,b\), there is also a smooth solution. Put \(a=p-b\) and

\[
C_{\tau,a}v
=\frac{(\tau^2-|a|^2)v+2(a\cdot v)a+2\tau a\times v}
{\tau^2+|a|^2}.
\]

Then \(q=C_{\tau,a}b\) and \(p'=C_{\tau,a}p=p+q-b\) satisfy (10). The denominator is positive because \(\tau\ne0\).

At \(w=z\), the kernel of \(D_b(z)\) has Bloch vector \(-b/\eta\). Since \(L_p(z)\) is invertible, (10) shows that this kernel is transported to the kernel of \(D_q(z)\). Therefore taking \(b=\eta M_j\) in the companion map yields exactly \(q=\eta M_{j+1}\) from (4). In particular, (5) has unit-length output spins and satisfies

\[
L_j'(w)D_j(w)=D_{j+1}(w)L_j(w),
\qquad
D_j(w)=(w-h)I+i\eta M_j\cdot\sigma.
\tag{11}
\]

## Periodic symplectic cancellation

On \(U_z\), the selected eigenline and all its propagated lines are smooth functions of the ring configuration: the eigenvalue of smaller modulus is simple and is distinguished without a local branch ambiguity.

Pull (9) back along this smooth periodic branch, using

\[
p=p_j,\quad q=\eta M_{j+1},\quad
p'=p_j',\quad b=\eta M_j.
\]

Sum over the ring. The two carrier-form sums cancel because \(M_N=M_0\). Hence

\[
\boxed{
\mathcal B_z^*\left(\sum_{j=0}^{N-1}\omega_\xi(p_j)\right)
=\sum_{j=0}^{N-1}\omega_\xi(p_j).
}
\tag{12}
\]

This identity includes the derivatives of the carrier eigenline with respect to all physical spins. It does not freeze the implicitly selected initial carrier. Thus \(\mathcal B_z\) is locally symplectic on \(U_z\).

## The inverse uses the larger eigenline

Multiplying (11) around the ring gives

\[
P'(w)D_0(w)=D_0(w)P(w).
\tag{13}
\]

Away from the two roots of \(\det D_0\), this is conjugacy. Polynomial continuation therefore shows that \(P\) and \(P'\) have identical trace and determinant polynomials. In particular, \(\mathcal B_z\) maps \(U_z\) into \(U_z\).

At \(w=z\), the matrix \(D_0(z)=i\eta(I+M_0\cdot\sigma)\) has kernel \([-M_0]\) and range \([+M_0]\). Its kernel is the input \(\lambda_s\) eigenline. An input \(\lambda_u\) eigenvector is not in that kernel, so (13) sends it to a nonzero output \(\lambda_u\) eigenvector spanning \([+M_0]\). Thus

\[
\boxed{
\text{the output larger-modulus eigenline has Bloch vector }+M_0.
}
\tag{14}
\]

This yields a global inverse construction on \(U_z\). Given \(n'\), choose the larger-modulus eigenline of \(P'(z)\), give it Bloch vector \(+M_0\), and propagate that line forward by \(L_j'(z)\). It closes periodically. At each site apply the inverse of (6) to the pair \((p_j',\eta M_j)\), producing \((p_j,\eta M_{j+1})\).

To check agreement with the prescribed propagation, take ranges in (11) at \(z\): the range of the right side is \([+M_{j+1}]\), while the left side is the image of \([+M_j]\) under \(L_j'(z)\). Hence the inverse local maps give exactly the propagated carrier. Multiplication again gives (13) and identical monodromy eigenvalues. Since the output range eigenline carries \(\lambda_u\), the kernel of \(D_0(z)\) in the reconstructed input must carry \(\lambda_s\). The inverse consequently returns to the selected smaller-eigenline branch.

The two constructions are smooth mutual inverses. Thus \(\mathcal B_z:U_z\to U_z\) is a symplectic diffeomorphism, not merely a local correspondence.

## Full-measure domain for nonzero displacement

Equal-modulus eigenvalues of an invertible two-by-two matrix imply

\[
\frac{(\operatorname{tr}P(z))^2}{\det P(z)}\in[0,4].
\]

Indeed, if \(r=\lambda_1/\lambda_2\) has modulus one, this ratio is \(2+r+r^{-1}\). Thus the complement of \(U_z\) lies in the zero set of the real-analytic function

\[
F(n)=\operatorname{Im}
\frac{(\operatorname{tr}P(z))^2}{(z^2+\xi^2)^N}.
\tag{15}
\]

This function is not identically zero. The identity

\[
L_{-n}(z)L_n(z)=(z^2+\xi^2)I
\]

allows cancellation of adjacent antipodal pairs when testing particular configurations. For odd \(N\), reduce to one spin. The ratio in (15) becomes

\[
\frac{4z^2}{z^2+\xi^2},
\qquad
\operatorname{Im}\frac{4z^2}{z^2+\xi^2}
=\frac{8\xi^2h\eta}{|z^2+\xi^2|^2}\ne0.
\tag{16}
\]

For even \(N\), reduce to two spins with scalar product \(c\). The ratio becomes

\[
\frac{4(z^2-\xi^2c)^2}{(z^2+\xi^2)^2}.
\tag{17}
\]

If this were real for every \(c\in[-1,1]\), its quadratic coefficient would make \((z^2+\xi^2)^{-2}\) real, and its linear coefficient would then make \(z^2\) real. This contradicts \(\operatorname{Im}z^2=2h\eta\ne0\).

A nonzero real-analytic function on the connected product of spheres has a null zero set. Therefore \(U_z\) has full product sphere measure. Combining this with (12) and the global inverse proves

\[
\boxed{
(\mathcal B_z)_*\bigotimes_{j=0}^{N-1}d\omega(n_j)
=\bigotimes_{j=0}^{N-1}d\omega(n_j).
}
\tag{18}
\]

Here \(d\omega\) is normalized uniform probability on the unit sphere. Values on the exceptional null set may be assigned arbitrarily when treating the map as a probability-space automorphism modulo null sets.

The assumption \(h\ne0\) matters. For \(z=i\eta\), \(0<\eta<\xi\), and \(N=2\), the ratio is

\[
\frac{4(\eta^2+\xi^2c)^2}{(\xi^2-\eta^2)^2}.
\tag{19}
\]

An open interval of \(c\) places it in \((0,4)\), giving equal-modulus eigenvalues on a positive-measure set. No general full-measure smaller-modulus branch for all purely imaginary probes is claimed.

## Equal-radius shift limit

Now set \(\eta=\xi\) and let \(h\to0\). Suppose the finite ring has no antipodal adjacent bond. At \(z=i\xi\),

\[
L_j(i\xi)=2i\xi\,\Pi_j,
\qquad
\Pi_j=\frac{I+n_j\cdot\sigma}{2}.
\]

The monodromy is rank one and has nonzero trace, with

\[
|\operatorname{tr}P(i\xi)|
=(2\xi)^N\prod_{j=0}^{N-1}
\sqrt{\frac{1+n_j\cdot n_{j+1}}2}>0.
\tag{20}
\]

Its two eigenvalues are therefore distinct, namely zero and this nonzero trace. The smaller eigenline extends smoothly through \(h=0\), where it is the kernel of \(L_0(i\xi)\), with Bloch vector \(-n_0\). Transport or the local refactorization then gives \(M_j=n_j\) at zero. Equation (5) yields

\[
\boxed{\mathcal B_{i\xi}(n)_j=n_{j+1}.}
\tag{21}
\]

This is a local smooth extension in the parameter for each nonsingular finite-ring configuration. It does not give a radius of parameter regularity uniform over the product measure or uniform in ring length.

## Commutation with the finite logarithmic flow

There is an exact finite-ring dynamical consequence. Let

\[
\mathcal H_N(n)
=-\sum_{j=0}^{N-1}\log\frac{1+n_j\cdot n_{j+1}}2.
\tag{22}
\]

Equation (20) expresses this Hamiltonian as

\[
\mathcal H_N
=-\log\frac{|\operatorname{tr}P(i\xi)|^2}{(2\xi)^{2N}}.
\tag{23}
\]

Thus every map \(\mathcal B_z\) above preserves \(\mathcal H_N\) wherever the bonds are nonantipodal. Together with symplecticity, this intertwines its Hamiltonian vector field. The Hamiltonian trajectories are complete on this open set: each nonnegative bond energy is bounded by the conserved total, so every bond denominator remains bounded away from zero along that finite-ring trajectory.

To verify that the branch domain \(U_z\) is also invariant along this flow, one can obtain all monodromy trace invariants without invoking a separate classical \(r\)-matrix theorem. Use the equal-radius branch with small real displacement \(r\), and write \(M_j(r)\) for its periodic carrier. Expanding (6) with \(\tau=-r\) and equal radii gives

\[
\left.\partial_rM_j(r)\right|_{r=0}
=Z_j
=\frac{n_j\times n_{j+1}}{\xi(1+n_j\cdot n_{j+1})}.
\tag{24}
\]

Indeed, at \(\tau=0\), the second output of (6) is \(b=p\) independently of \(q\), so its first derivative receives no contribution from the derivative of the next carrier. Its explicit parameter derivative is \(-2p\times q/|p+q|^2\), and \(\tau=-r\) gives (24).

If \(S(n)_j=n_{j+1}\), the centered map \(S^{-1}\mathcal B_{r+i\xi}\) is the identity at zero and has tangent

\[
\left.\partial_r(S^{-1}\mathcal B_{r+i\xi}n)_j\right|_{r=0}
=Z_j-Z_{j-1}
=\{n_j,\mathcal H_N\}.
\tag{25}
\]

Both the shift and the Bäcklund map preserve \(\operatorname{tr}P(w)\) for every spectral argument \(w\). Differentiating that exact invariance at \(r=0\), justified by the configurationwise smooth extension above, proves conservation of every \(\operatorname{tr}P(w)\) under the logarithmic Hamiltonian flow. Its determinant is fixed by the radii. Consequently \(U_z\) is invariant under that flow.

Let \(\Phi_t^{(N)}\) denote the complete finite-ring logarithmic flow with the bracket convention (2). On the nonsingular part of \(U_z\), the symplectic and Hamiltonian identities therefore give

\[
\boxed{
\mathcal B_z\Phi_t^{(N)}
=\Phi_t^{(N)}\mathcal B_z,
\qquad t\in\mathbb R.
}
\tag{26}
\]

Since the complement has product measure zero, this is also a commutation identity of probability-space automorphisms modulo null sets. The corresponding stationary finite-ring path law is invariant under applying \(\mathcal B_z\) simultaneously at all times.

## Remaining thermodynamic premise

The result supplies honest finite-periodic measure-preserving rapidity maps. The [sequential reconstruction](sequential-carrier-reconstruction.md) supplies an exponential inverse-product contraction for independent input spins with an independent terminal line. A periodic monodromy eigenline is dependent on the entire ring. Therefore that estimate alone cannot be applied directly to it. A proof of fixed-nonzero-rapidity convergence of the selected periodic branch to the infinite Bäcklund map still needs to control this dependence, for example by a separate random-product argument.

Even such convergence needs a selection argument to identify the finite-ring Hamiltonian time flow with the selected infinite time flow. Agreement of the local generator on ordinary smooth cylinders is insufficient as a Hilbert-space core argument: those cylinders need not lie in the Hilbert-space generator domain because the logarithmic bond current has infinite second moment. There is a potential route through the simultaneous path-law invariance furnished by (26): in \(L^p\), \(1<p<2\), local coordinates do lie in the selected generator domain. If the limiting two-time conditional operators commute with the selected time group, their pathwise integral equation can identify them with that group without assuming a cylinder core. Passing (26) to the limit and obtaining that group commutation require separate proofs.

The local symplectic and inverse-branch premises are proved above. The critical thermodynamic selection step remains separate; no uniqueness assertion for arbitrary infinite-chain solutions is made.
