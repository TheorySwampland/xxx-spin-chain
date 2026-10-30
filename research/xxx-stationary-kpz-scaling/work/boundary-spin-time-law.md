# Exact physical-time law for the boundary spin

Date: 2026-10-29. Status: exact operator identity, fixed-parameter domain argument, and short-time scaling data; not independently reviewed. No numerical calculation is used. The physical dynamics is the original XXX Hamiltonian throughout.

## Result

The bounded spin algebra constructed in [the boundary-spin note](boundary-spin-algebra.md) obeys an exact physical-time equation. Take \(s\in\{1/2,1,3/2,\ldots\}\), and put

\[
a=s+\frac12,\qquad D=\lambda^2+a^2,
\]

and preserve the ordered train \(U_xU_{x+1}\cdots U_R\). Then

\[
\boxed{
\delta\boldsymbol B_x
=i\left[
\boldsymbol S_{x-1}\cdot\boldsymbol S_x
+\frac{\boldsymbol S_x\cdot\boldsymbol B_{x+1}}D,
\boldsymbol B_x\right],\qquad \delta=i[H,\cdot].
}
\tag{1}
\]

This holds in the domain of the tracial \(L^2\) generator at every fixed \(s,\lambda\). It uses the next boundary spin and two physical spins, without a local thermodynamic closure.

The same identity has the exact current-difference form

\[
\delta\boldsymbol B_x
=\boldsymbol j_{x-1}-\theta_{s,\lambda}(\boldsymbol j_{x-1}),
\tag{2}
\]

where \(\theta\) is the spin-chain transformation constructed in [the transformation dynamics note](boundary-transform-dynamics.md). Thus the boundary spin is a height difference between two intertwined copies of the physical spin chain.

Exact two-point derivatives show a drift velocity of order \(a^{-1}\) across a static correlation length of order \(a^2\). On \(\lambda=ua\), the variables \(x\sim a^2\), \(t\sim a^3\) therefore have a finite initial advective response, with velocity \(u/(1+u^2)\). This identifies a candidate time scale from microscopic identities. It does not prove a physical-time scaling limit: the orthogonal-force second moment is larger than the square of this drift frequency.

## Local Sutherland identity

Write the unnormalized auxiliary matrix as

\[
L_x=\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol S,
\qquad U_x=L_x/\sqrt D,
\]

where \(\boldsymbol S\) here acts in the auxiliary spin-\(s\) space. For neighboring physical sites,

\[
[\boldsymbol\sigma_x\cdot\boldsymbol S,
\boldsymbol\sigma_{x+1}\cdot\boldsymbol S]
=i(\boldsymbol\sigma_x\times\boldsymbol\sigma_{x+1})\cdot\boldsymbol S.
\]

Using \(h_{x,x+1}=P_{x,x+1}/2-1/4\) and
\((\boldsymbol\sigma_x\times\boldsymbol\sigma_{x+1})P_{x,x+1}
=i(\boldsymbol\sigma_x-\boldsymbol\sigma_{x+1})\), one obtains

\[
[h_{x,x+1},L_xL_{x+1}]=\frac12(L_x-L_{x+1}).
\]

The derivative of the normalization cancels from the antisymmetric derivative combination. Consequently

\[
\boxed{
[h_{x,x+1},U_xU_{x+1}]
=\frac i2\left(U_x'U_{x+1}-U_xU_{x+1}'\right),
}
\tag{3}
\]

where prime means differentiation with respect to \(\lambda\) at fixed auxiliary spin.

For \(W_{x,R}=U_x\cdots U_R\), the internal-bond commutator telescopes:

\[
[H_{[x,R]},W_{x,R}]
=\frac i2\left(U_x'U_{x+1}\cdots U_R
-U_x\cdots U_{R-1}U_R'\right).
\tag{4}
\]

The derivatives remain at the two ends. Equation (4) is not a derivative of the entire half-infinite spin embedding with respect to rapidity.

## Taking the half-line limit in the generator domain

Let

\[
X_{x,R}^\alpha=W_{x,R}^\dagger S^\alpha W_{x,R},\qquad
B_{x,R}^\alpha=\operatorname{tr}_s X_{x,R}^\alpha.
\]

Set \(A_R=1/2+\boldsymbol\sigma_R\cdot\boldsymbol S\). Unitarity gives the exact one-gate derivative

\[
U_R^\dagger U_R'=\frac{iA_R}{D}.
\]

Combining (4) with the two physical boundary bonds yields

\[
\begin{aligned}
\delta B_{x,R}^\alpha
={}&i[h_{x-1,x},B_{x,R}^\alpha]
-\frac12\Phi_{x+1,R}
\left(\partial_\lambda[U_x^\dagger S^\alpha U_x]\right)\\
&+\operatorname{tr}_s\,i\left[
h_{R,R+1}-\frac{A_R}{2D},X_{x,R}^\alpha\right].
\end{aligned}
\tag{5}
\]

The derivative in the second term is only of the displayed first gate, with its auxiliary spin held fixed. The tail map is then applied at the same rapidity.

At fixed \(s,\lambda\), [norm saturation and the density-transfer estimate](boundary-spin-algebra.md) give exponential \(L^2\) bounds on

\[
X_{x,R}^\alpha-B_{x,R}^\alpha\otimes I,
\qquad B_{x,R}^\alpha-B_x^\alpha,
\qquad B_{x,R}^\alpha-B_{x,R-1}^\alpha.
\]

The auxiliary part of the last commutator in (5), evaluated on \(B_{x,R}\otimes I\), has zero auxiliary trace. Its remaining error is bounded by the auxiliary-decoupling norm times
\(2\|h_{R,R+1}-A_R/(2D)\|\). The physical boundary commutator is bounded by

\[
\|[h_{R,R+1},B_{x,R}]\|_2
\leq2\|h\|\,\|B_{x,R}-B_{x,R-1}\|_2,
\]

using the martingale conditional expectation. Thus the entire right endpoint tends to zero in \(L^2\).

The left endpoint converges by the multiplicative tail embedding. If

\[
\mathscr U_x=\frac{1/2+i\lambda+
\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}}{\sqrt D},
\]

then \(B_x=\mathscr U_x^\dagger B_{x+1}\mathscr U_x\), and

\[
-\frac12\partial_\lambda^{\rm gate}B_x
=\frac{i}{2D}
[1/2+\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1},B_x].
\]

This proves convergence of both \(B_{x,R}\) and \(\delta B_{x,R}\). Closedness of the tracial generator places \(B_x\) in its domain and proves (1). All operators on its right side are bounded at fixed \(s,\lambda\). No uniform large-\(a\) exchange of the spatial and time limits has been made.

The independent transformation argument proves (2): total spin conservation in the local exchange gives
\(\theta(\boldsymbol S_x)=\boldsymbol S_x+\boldsymbol B_{x+1}-\boldsymbol B_x\). Time intertwining and spin continuity imply that
\(\delta B_x-[j_{x-1}-\theta(j_{x-1})]\) is invariant under lattice shifts. Tracial shift ergodicity and its zero-mean vector character force it to vanish.

## One-gate expansion and conditional expectation

Let \(\boldsymbol B=\boldsymbol B_{x+1}\), independent of the physical spin at \(x\). Put \(c_s=s(s+1)\). Exact spin-half multiplication gives

\[
\boxed{
B_x^\alpha=rB^\alpha
+\frac1D\sum_\beta\sigma_x^\beta
\left[c_s\delta_{\alpha\beta}
-\frac12\{B^\alpha,B^\beta\}
+\lambda\epsilon_{\alpha\beta\gamma}B^\gamma\right],
\qquad r=1-\frac1D.
}
\tag{6}
\]

The tracial conditional expectation over site \(x\) is therefore

\[
\mathbb E_xB_x^\alpha=rB_{x+1}^\alpha.
\]

Write \(\chi=c_s/3\). Iteration gives the exact spatial covariance

\[
C_B(n,0):=\tau(B_n^\alpha B_0^\alpha)=\chi r^{|n|}.
\tag{7}
\]

In particular its correlation length is asymptotic to \(D\) at large \(D\). These statements agree with the full spatial process analysis in [the spatial-law note](boundary-spin-spatial-law.md); the calculation here uses them only to determine physical-time derivatives.

## Exact first physical-time derivative

Trace equation (1) over physical site \(x\). The trace of the bond commutator vanishes. The remaining term is minus one half the one-gate rapidity derivative in (5), so

\[
\boxed{\mathbb E_x\delta B_x^\alpha
=-\frac{\lambda}{D^2}B_{x+1}^\alpha.}
\tag{8}
\]

For \(n\geq1\), the other boundary spin lies in the right tail. Equations (7)–(8) imply

\[
\tau(\delta B_0^\alpha B_n^\alpha)
=-\frac{\chi\lambda}{D^2}r^{n-1}.
\]

Stationarity reverses the sign when the differentiated spin is the one on the right. Hence, for
\(C_B(n,t)=\tau(\alpha_t(B_n^\alpha)B_0^\alpha)\),

\[
\left.\partial_t C_B(n,t)\right|_{t=0}
=\frac{\chi\lambda}{D^2}
\operatorname{sgn}(n)r^{|n|-1}\quad(n\ne0),
\]

and the derivative at \(n=0\) is zero. Fourier transformation gives

\[
\widehat C_B(k,0)=
\frac{\chi(1-r^2)}{1-2r\cos k+r^2},
\]

\[
\boxed{
\frac{\partial_t\widehat C_B(k,0)}{\widehat C_B(k,0)}
=-i v_B\sin k,\qquad
v_B=\frac{2\lambda}{2D-1}.
}
\tag{9}
\]

This is an exact initial frequency moment, not an assertion that the full propagator equals \(e^{-itv_B\sin k}\).

## Exact acceleration covariance

The time law gives additional information about the force omitted by that simple drift. For a fixed component, define

\[
K_B(n)=\tau(\delta B_n^\alpha\delta B_0^\alpha).
\]

The complete result is

\[
\boxed{
K_B(0)=\frac\chi D,\qquad
K_B(1)=K_B(-1)=\frac{\chi(\lambda^2-a^2)}{2D^3},
\qquad
K_B(n)=-\frac{\chi\lambda^2}{D^4}r^{|n|-2}\quad(|n|\geq2).
}
\tag{10}
\]

Here is a local derivation of its normalization and nearest-neighbor value. Split (1) into its physical-bond term and its internal boundary term. The first contains the independent traceless spin at \(x-1\), so the cross covariance with the second is zero. Tracing the first over that spin gives

\[
\|i[h_{x-1,x},B_x^\alpha]\|_2^2
=\frac12\chi(1-r^2)
=\chi\left(D^{-1}-\frac12D^{-2}\right).
\]

The internal commutator has squared norm \(\chi/(2D^2)\), because conjugation preserves the norm of
\([\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1},B_{x+1}^\alpha]\), whose squared norm is \(2\chi\). Their sum is \(\chi/D\).

For the nearest-neighbor contraction, write the internal term at \(x\) as \(I_x=-\tfrac12\partial_\lambda^{\rm gate}B_x\). Its physical-Pauli coefficient is

\[
(I_x)_\beta^\alpha=
\frac{\lambda}{D^2}
\left[c_s\delta_{\alpha\beta}-\frac12\{B^\alpha,B^\beta\}\right]
+\frac{\lambda^2-a^2}{2D^2}
\epsilon_{\alpha\beta\gamma}B^\gamma.
\]

Only the physical bond shared with \(\delta B_{x+1}\) survives. Cyclicity reduces it to a trace of
\(S_{x+1}^\beta[B^\alpha,(I_x)_\beta^\alpha]\). The symmetric rank-three tensor trace vanishes by SU(2), while

\[
\tau(S_{x+1}^\beta B_{x+1}^\beta)=\frac\chi D
\]

follows directly from (6). This gives the middle formula in (10). For separation at least two, apply (8) and tracial antisymmetry of \(\delta\) twice, giving the final geometric tail.

The normalized single-boundary second-frequency moment is exactly

\[
\frac{\|\delta B_x^\alpha\|_2^2}{\|B_x^\alpha\|_2^2}=\frac1D.
\tag{11}
\]

For example \(s=1/2,\lambda=0\) has \(U_x=P_{x,\mathrm{aux}}\) and \(B_x=S_x\); (1) and (10) reduce to the ordinary spin continuity equation and its current covariance. This is a convention check, not a finite-size scaling argument.

## Large-spin physical-time scale

Fix real \(u\), set \(\lambda=ua\), and write \(d=1+u^2\). Let

\[
n_x^\alpha=B_x^\alpha/a,
\qquad X=x/a^2,\qquad T=t/a^3.
\]

At equal time, (7) gives

\[
\tau(n_{\lfloor a^2X\rfloor}^\alpha n_0^\alpha)
\longrightarrow\frac13e^{-|X|/d}.
\]

For \(X\ne0\), the exact first derivative gives

\[
\left.\partial_T
\tau(n_{\lfloor a^2X\rfloor}^\alpha(a^3T)n_0^\alpha)
\right|_{T=0}
\longrightarrow
\frac{u}{3d^2}\operatorname{sgn}(X)e^{-|X|/d}.
\tag{12}
\]

It is the derivative of the translated equal-time covariance with velocity

\[
\boxed{v_{\mathrm{macro}}=\frac{u}{1+u^2}.}
\]

Equivalently, at \(k=K/a^2\), the initial frequency from (9) obeys
\(a^3v_B\sin k\to uK/d\). Thus the combination of a static length \(a^2\) and a drift \(a^{-1}\) selects \(a^3\) as an initial advection scale. At \(u=0\) this drift vanishes.

The second moment prevents treating this as a closed advection equation. From (10),

\[
\widehat K_B(k)=\frac\chi D
+\frac{\chi(\lambda^2-a^2)}{D^3}\cos k
-\frac{2\chi\lambda^2}{D^4}
\operatorname{Re}\frac{e^{2ik}}{1-re^{ik}}.
\]

For fixed \(K\), its ratio to the static covariance satisfies

\[
\boxed{
\frac{\widehat K_B(K/a^2)}{\widehat C_B(K/a^2,0)}
=\frac{1+d^2K^2}{2a^4d^2}+o(a^{-4}).
}
\tag{13}
\]

The drift frequency squared is only of order \(a^{-6}\). Hence a larger orthogonal-force second moment remains after subtracting the drift projection. On the candidate \(a^3\) time scale the rescaled second-frequency moment diverges as \(a^2\).

This does not disprove a long-time \(a^3\) limit. Small fast spectral tails can dominate moments while carrying vanishing total weight, exactly as in the density-resolvent problem. It does show why an initial drift identity cannot establish that limit, and specifies the residual whose memory must be controlled.

## A direct bound on the physical density resolvent

The transformed spin chain supplies a rigorous bridge to the target observable. Since \(\theta\) is an \(L^2\) isometry commuting with time and space translations, every nonnegative spectral filter \(f(\mathcal L)\) obeys

\[
\|f(\mathcal L)^{1/2}(S-\theta S)\|^2
\leq4\|f(\mathcal L)^{1/2}S\|^2.
\]

The exchange identity gives \(S_x-\theta(S_x)=B_x-B_{x+1}\). Let \(R_B(k,z)\) be the Laplace transform of the unnormalized boundary-spin covariance. Taking \(f(\omega)=z/(z^2+\omega^2)\) yields the momentum-fiber quadratic-form inequality

\[
\boxed{4\sin^2(k/2)\,\operatorname{Re}R_B(k,z)
\leq R(k,z),}
\tag{14}
\]

where \(R\) on the right is the input's susceptibility-normalized physical density resolvent. The same statement can be read directly after nonnegative momentum averaging, avoiding any plane-wave normalization. The real part is necessary because the boundary-spin frequency measure need not be symmetric at fixed \(\lambda,k\).

For example, Jensen's inequality in the positive boundary spectral measure gives

\[
\operatorname{Re}R_B(k,z)
\geq\frac{z\widehat C_B(k,0)}
{z^2+\widehat K_B(k)/\widehat C_B(k,0)}.
\]

Together with (14), this is a completely explicit physical-density lower bound. On \(k\asymp a^{-2}\), \(z\asymp a^{-3}\), however, its susceptibility-normalized scaled value is only of order \(a^{-2}\). The moment estimate therefore does not yet control the target profile. A stronger low-frequency boundary estimate would transfer through (14) without assuming that the boundary spin itself is the physical magnetization density.

## Scope of the new dynamical variable

The boundary spin is a genuine bounded quantum observable in the tracial closure, with a fixed spatial construction and an exact Hamiltonian time law. At every equal physical time its stationary spatial law remains the one established by the boundary-spin construction. Multitime classical commutativity and convergence are separate questions.

Equations (1), (2), (9), and (10) now provide microscopic constraints on any proposed large-spin orientation dynamics: a local boundary Hamiltonian, an exact current difference, an initial drift, and an explicit force covariance. They do not identify the boundary spin with a local thermodynamic magnetization field or with a single Bethe string. In particular, no Landau–Lifshitz closure, white-noise force, or KPZ profile has been assumed.

The next dynamical target is the low-frequency distribution of the force remaining after the drift projection on the joint scale \(k\asymp a^{-2}\), \(\omega\asymp a^{-3}\). Establishing that distribution, and relating this boundary observable back to the physical spin two-point function, are still required to address the original conjecture.
