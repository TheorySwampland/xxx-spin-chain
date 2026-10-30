# A finite-tail rapidity tangent limit

Date: 2026-10-29. Status: analytic finite-horizon derivative limit, not independently reviewed outside this exploration. No numerical computation was performed.

For a fixed positive giant-spin label and a finite scaled spatial interval, differentiating the exact carrier train with respect to rapidity commutes with its classical diffusion limit. The tangent converges jointly with the carrier and the physical noise, in every fixed mixed moment, to the linearized common-noise sphere equation.

The initial auxiliary spin must be independent of rapidity. The estimates below grow exponentially with the scaled interval length divided by the squared giant-spin label. They do not justify removing a remote initial boundary uniformly. In particular they do not contradict the logarithmic stationary tangent variance established in [the rapidity-flow analysis](rapidity-flow-limit.md).

The subsequent [stationary quantum tangent construction](stationary-quantum-tangent.md) obtains stationary $L^p$ matching for $1<p<2$ by a different route: an exact coincident two-carrier matrix law and a uniform bounded regularization. It does not extend the finite-tail $L^2$ estimate below to an infinite stationary tail.

## Scaling and exact differentiated recursion

Let $a=s+1/2$, $\xi_\delta=\delta a\to\xi>0$, and choose $\lambda=y/\delta$. The spin $a$ and therefore $\xi_\delta$ are held fixed when differentiating $y$. Start the finite train from the single auxiliary spin

\[
n_\delta(0)=\frac{\boldsymbol S_{\rm aux}}a,
\qquad \partial_y n_\delta(0)=0.
\]

The same initial auxiliary algebra is used when comparing different rapidities. Each new physical Pauli site is independent of the old algebra in the product trace. Write

\[
\eta=\frac\delta{\xi_\delta}=\frac1a,
\qquad \rho=\frac y{\xi_\delta},
\qquad K=\partial_\rho n=\xi_\delta\partial_y n.
\tag{1}
\]

In these variables the exact recursion from [the joint boundary law](joint-boundary-spin-law.md) is

\[
n'^\beta=q n^\beta
+\eta\sum_\alpha\sigma^\alpha F^{\beta\alpha}(n),
\qquad q=1-\frac{\eta^2}{1+\rho^2},
\tag{2}
\]

\[
F^{\beta\alpha}(n)
=\frac1{1+\rho^2}
\left[
\delta_{\alpha\beta}
-\frac12\{n^\alpha,n^\beta\}
+\rho\epsilon_{\beta\alpha\gamma}n^\gamma
-\frac{\eta^2}{4}\delta_{\alpha\beta}
\right].
\tag{3}
\]

The old components obey $\|n^\alpha\|\leq1$ and

\[
[n^\alpha,n^\beta]
=i\eta\epsilon_{\alpha\beta\gamma}n^\gamma,
\qquad \sum_\alpha(n^\alpha)^2=1-\frac{\eta^2}4.
\tag{4}
\]

Differentiating the finite train is legitimate at every finite length. With subscripts $\rho$ denoting coefficient derivatives at fixed $n$,

\[
\boxed{
K'^\beta=qK^\beta+q_\rho n^\beta
+\eta\sum_\alpha\sigma^\alpha
\left(D_nF^{\beta\alpha}(n)[K]+F_\rho^{\beta\alpha}(n)\right),
\qquad K(0)=0.
}
\tag{5}
\]

The noise derivative is explicit:

\[
D_nF^{\beta\alpha}[K]
=\frac{-\frac12\bigl(\{K^\alpha,n^\beta\}
+\{n^\alpha,K^\beta\}\bigr)
+\rho\epsilon_{\beta\alpha\gamma}K^\gamma}{1+\rho^2},
\qquad
q_\rho=\frac{2\eta^2\rho}{(1+\rho^2)^2}.
\tag{6}
\]

All coefficient derivatives of $F$ in $\rho$ through any fixed order, and its polynomial derivatives in $n$, have absolute bounds independent of real $\rho$ and $0<\eta\leq1$. Also $q_\rho,q_{\rho\rho}=O(\eta^2)$ uniformly. This dimensionless form makes the dependence on $\xi$ transparent.

## Uniform finite-horizon moment

For an even integer $p\geq2$, let

\[
M_p(r)=\sum_\beta\|K^\beta(r)\|_p^p,
\qquad \|A\|_p^p=\tau(|A|^p).
\]

The tangent components are Hermitian. If $G^{\beta\alpha}=D_nF^{\beta\alpha}[K]+F_\rho^{\beta\alpha}$, then

\[
\sum_{\alpha,\beta}\|G^{\beta\alpha}\|_p^p
\leq C_p(1+M_p).
\tag{7}
\]

Expand the even power of (5), retain the operator order in every monomial, and trace the fresh Pauli site. Every term with exactly one noise factor vanishes because its fresh-site trace is zero. A term with $k\geq2$ noise factors carries $\eta^k\leq\eta^2$ and is bounded by tracial Hölder and (7). The deterministic addition $q_\rho n$ already carries $\eta^2$. Since $0\leq q\leq1$, this gives

\[
\boxed{M_p(r+1)\leq(1+C_p\eta^2)M_p(r)+C_p\eta^2.}
\tag{8}
\]

No operator-norm bound on $K$ is used. Such a bound obtained by summing absolute one-step increments would be inadequate on the diffusive number of steps.

The scaled spatial coordinate is $u=r\delta^2$. Consequently $r\eta^2=u/\xi_\delta^2$, and discrete Gronwall yields

\[
\boxed{
\sup_{r\leq T/\delta^2}M_p(r)
\leq C_p\left(e^{C_pT/\xi_\delta^2}-1\right).
}
\tag{9}
\]

Interpolation gives bounds for every finite $p$. In terms of the rapidity tangent $J_\delta=\partial_y n_\delta=K/\xi_\delta$,

\[
\boxed{
\sup_{u\leq T}\sum_\beta\|J_\delta^\beta(u)\|_p^p
\leq C_p\xi_\delta^{-p}e^{C_pT/\xi_\delta^2}.
}
\tag{10}
\]

The harmless subtraction of one in (9) records the zero initial tangent. The coarser bound (10) is sufficient for all convergence arguments below. Its constants can be taken uniformly for all real $y$; restricting $y$ to a compact set is not needed for these moment bounds.

## Second tangent and difference quotient

Let $L=\partial_\rho^2n$. Differentiating (5) once more gives

\[
\boxed{
\begin{aligned}
L'={}&qL+2q_\rho K+q_{\rho\rho}n\\
&+\eta\sigma\cdot\bigl[
D_nF[L]+D_n^2F[K,K]
+2D_nF_\rho[K]+F_{\rho\rho}\bigr],
\qquad L(0)=0.
\end{aligned}
}
\tag{11}
\]

The equation is linear in its highest derivative $L$ and has forcing at most quadratic in $K$. The same fresh-site even-moment expansion therefore bounds its $p$-th moments in terms of the already controlled $2p$-th moments of $K$. Another Gronwall estimate gives

\[
\sup_{r\leq T/\delta^2}\sum_\beta\|L^\beta(r)\|_p^p
\leq C_p e^{C_pT/\xi_\delta^2}.
\tag{12}
\]

The constants remain uniform in $\rho$. Hence for a dimensionless parameter difference $h$,

\[
\boxed{
\sup_{u\leq T}
\left\|K_\delta(\rho,u)
-\frac{n_\delta(\rho+h,u)-n_\delta(\rho,u)}h\right\|_p
\leq C_p|h|e^{C_pT/\xi_\delta^2}.
}
\tag{13}
\]

This follows by integrating the second derivative, so it does not differentiate a previously obtained inequality. In physical rapidity coordinates it implies

\[
\left\|J_\delta(y,u)
-\frac{n_\delta(y+\varepsilon,u)-n_\delta(y,u)}\varepsilon\right\|_p
\leq C_p|\varepsilon|\xi_\delta^{-2}e^{C_pT/\xi_\delta^2}.
\tag{14}
\]

## Tangent commutator

The tangent variables need not commute at finite $a$. Their commutators can nevertheless be controlled directly. Define

\[
C^{\alpha\beta}=[n^\alpha,K^\beta],
\qquad E^{\alpha\beta}=[K^\alpha,K^\beta].
\]

Expanding (2) and (5), with the fresh Pauli matrices commuting with the old algebra, gives a triangular hierarchy.

* For $C$, the terms linear in the fresh noise consist of bounded linear combinations of $C$ and terms containing $[n,n](K+1)$. Products of two fresh Pauli matrices add an anticommutator source of size $\eta^2(K+1)$ and an old-algebra commutator source of size $\eta^2(C+[n,n](K+1))$.
* For $E$, the corresponding linear terms are bounded linear combinations of $E$, terms of type $CK$, and terms of type $[n,n](K^2+1)$. Fresh-Pauli multiplication additionally gives sources of size $\eta^2(K^2+1)$.

These claims follow by expanding commutators of the polynomial coefficients in (3) and (6), using $[AB,C]=A[B,C]+[A,C]B$. The only quadratic coefficient in $n$ is the displayed anticommutator, and the tangent noise is linear in $K$, so no term containing an uncontrolled commutator multiplied by another tangent is needed: $C$ is controlled before $E$.

Equation (4) bounds $[n,n]/\eta$ in operator norm. Rescale $C$ and $E$ by $\eta$, and apply the same fresh-site moment expansion as in (8). First control $C/\eta$ using the moments of $K$. Then control $E/\eta$ using those of $K$ and $C/\eta$, with Hölder and higher even moments for their products. This gives, for every fixed finite $p$,

\[
\sup_{r\leq T/\delta^2}
\left(\|C(r)\|_p+\|E(r)\|_p\right)
\leq C_p\eta e^{C_pT/\xi_\delta^2}.
\tag{15}
\]

In the original normalization,

\[
\boxed{
\|[n_\delta^\alpha,J_\delta^\beta]\|_p
\leq C_p\frac\delta{\xi_\delta^2}e^{C_pT/\xi_\delta^2},
\qquad
\|[J_\delta^\alpha,J_\delta^\beta]\|_p
\leq C_p\frac\delta{\xi_\delta^3}e^{C_pT/\xi_\delta^2}.
}
\tag{16}
\]

For distinct retained spatial times, freeze the earlier operator and repeat the recurrence for its commutator with the evolving $n$ and $K$. The same triangular estimates give vanishing commutators on every fixed finite horizon. Retaining the physical Pauli partial sum adds the usual fresh-site source of size $\eta^2$ in dimensionless noise units; the same argument applies. These are direct source estimates, not formal derivatives of the original carrier commutator estimate.

## Classical tangent and convergence

Let $N_y$ solve the finite-horizon carrier equation with a rapidity-independent initial orientation,

\[
dN=V_y(N)dW-\frac ND\,du,
\qquad
V_y(n)=\frac{\xi P_n+yR_n}{D},
\qquad D=\xi^2+y^2,
\tag{17}
\]

where $N(0)$ is uniform on $S^2$ and independent of the physical-noise limit $W$. For all rapidities the same initial $N(0)$ and Brownian path are used. Smooth coefficients on the sphere give a differentiable finite-time stochastic flow in its parameter. Its tangent $J=\partial_yN$ satisfies

\[
\boxed{
dJ=\left(D_nV_y(N)[J]+\partial_yV_y(N)\right)dW
+\left(-\frac JD+\frac{2y}{D^2}N\right)du,
\qquad J(0)=0,
}
\tag{18}
\]

\[
D_nV_y(n)[J]
=-\frac\xi D(Jn^{\mathsf T}+nJ^{\mathsf T})
+\frac yD R_J,
\qquad
\partial_yV_y(n)
=-\frac{2\xi y}{D^2}P_n
+\frac{\xi^2-y^2}{D^2}R_n.
\tag{19}
\]

In particular $N\cdot J=0$. The same dimensionless estimates as above give every finite tangent moment and finite-horizon difference-quotient bound for this SDE.

A direct way to identify the quantum tangent limit is to use (14), rather than relying on moment determinacy for an unbounded tangent variable. Fix a nonzero $\varepsilon$ and apply the existing finite-label diffusion limit to the labels $y$ and $y+\varepsilon$, jointly with the physical Pauli noise. Its proof allows the common initial auxiliary spin used here: the initial cross-label commutators are $O(1/a)$ instead of zero, and the commutator recurrence retains the same vanishing bound. The limiting initial orientations are equal to the same uniform $N(0)$, rather than independent.

Thus the fixed-$\varepsilon$ quantum difference quotients converge in every mixed moment to the corresponding classical difference quotients. Now let $\varepsilon\to0$. Bounds (10), (12), and (14), together with tracial Hölder, make the error in any fixed mixed word tend to zero uniformly in $\delta$. The analogous classical bounds do the same on the limiting side. It follows that, at every fixed finite list of spatial times,

\[
\boxed{
(n_\delta,\partial_y n_\delta,W_\delta)
\longrightarrow (N,\partial_yN,W)
\quad\text{in all fixed mixed moments}.
}
\tag{20}
\]

The limiting variables commute. The statement extends to finitely many rapidities and their tangents by taking a finite collection of difference quotients first. Higher even moments provide uniform integrability for every fixed polynomial word. This argument does not assume that a general unbounded tangent law is determined by its moment sequence.

For the finite-interval output noise,

\[
Y_\delta(u)=W_\delta(u)
-2\xi_\delta[n_\delta(u)-n_\delta(0)],
\]

the initial derivative is zero, so (20) also proves

\[
\boxed{
\partial_yY_\delta(u)=-2\xi_\delta J_\delta(u)
\longrightarrow -2\xi J(u)=\partial_yY(u)
}
\tag{21}
\]

jointly in fixed mixed moments with the other fields. Differentiating an ordered polynomial expectation inserts these tangents in its corresponding factors. Thus its rapidity derivative converges to the classical chain-rule derivative. All estimates are uniform on compact sets with $\xi$ bounded away from zero.

## Where uniformity fails

The explicit bounds deteriorate as $\xi^{-p}\exp(C_pT/\xi^2)$ for the first tangent and $\xi^{-2p}\exp(C_pT/\xi^2)$ for the second. These are sufficient finite-horizon bounds, not claimed sharp asymptotics. A simultaneous $\xi\downarrow0$ limit would require stronger estimates than the ones proved here.

More basically, stationarity in the common input noise is obtained by sending the initial carrier boundary to the remote spatial past. Although the carrier itself loses its initial condition, its stationary rapidity tangent has a logarithmically divergent second moment in the giant limit. The finite-tail hypothesis here therefore cannot be removed by an appeal to carrier synchronization or to the one-label spatial spectral gap. Parameter differentiation of a stationary common-noise family is a distinct operation from differentiating a finite train with a parameter-independent initial auxiliary spin.

Finally, the microscopic physical-Hamiltonian tangent occurs at the fundamental label $a=1,\lambda=0$, for which $\xi_\delta=\delta$. It lies outside every fixed-positive-$\xi$ regime of this theorem. Neither (20) nor the exact transfer-charge rapidity identity supplies the additional uniform limit needed to identify physical time on the $\delta^{-3}$ scale.
