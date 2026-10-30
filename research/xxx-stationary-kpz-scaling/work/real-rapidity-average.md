# Current primitive for a real-rapidity probe

Date: 2026-10-30. Status: exact fixed-parameter extension of the carrier cocycle argument, not independently reviewed. No numerical computation was performed.

The spin drift of a boundary transformation is independent of its real rapidity. After subtracting that drift, its height has no invariant component at zero physical momentum. The same statement holds for the ratio of transformations at opposite rapidities, whose drift vanishes exactly and which preserves spatial reflection. These facts give a joint small-momentum, large-iteration little-o estimate for the triangular current primitive. They do not prove a Fejér bound for the current itself.

The [phase calculation](nonzero-rapidity-probe.md) is the primary summary for this batch. The present note concerns coherent averages of a fixed unitary probe. Its [low-weight height content](opposite-rapidity-height.md) and the distinct [positive rapidity average](rapidity-probe-averaging.md) are treated separately.

## Drift and residual height

Fix the shifted auxiliary size $b=s+1/2\geq1$ and real rapidity $\lambda$. Write

\[
\Theta_\lambda=\theta_{b-1/2,\lambda},\qquad
B_{\lambda,x}=B_{b,\lambda;x}^z,\qquad
\chi_b=\frac{b^2-\frac14}{3},\qquad
D=b^2+\lambda^2.
\tag{1}
\]

Use the zero-momentum susceptibility space throughout this section. The [exact carrier covariance](boundary-spin-transform.md#static-cross-kernel) gives, with $r=1-D^{-1}$,

\[
\tau(B_{\lambda,0}S_y^z)
=\frac{\chi_b}{D}r^y\mathbf1_{y\geq0},
\qquad
\tau(B_{\lambda,0}B_{\lambda,x})=\chi_b r^{|x|}.
\]

Summing these convergent geometric series proves

\[
\boxed{
(S^z,B_\lambda)_0=\chi_b,\qquad
\|B_\lambda\|_0^2=\chi_b(2D-1),\qquad
v_b=\frac{(S^z,B_\lambda)_0}{\|S^z\|_0^2}=4\chi_b.
}
\tag{2}
\]

In particular $v_b$ is independent of $\lambda$. Define

\[
d_\lambda=B_\lambda-v_bS^z.
\]

Its exact squared norm is

\[
\boxed{
\|d_\lambda\|_0^2
=2\chi_b\left[\frac{b^2-1}{3}+\lambda^2\right].
}
\tag{3}
\]

The drift in (2) concerns a signed spin correlation. If
$C_\lambda(x,N)=\tau(\Theta_\lambda^N(S_x^z)S_0^z)$, the exchange identity and trace preservation imply

\[
4\sum_x C_\lambda(x,N)=1,
\qquad
4\sum_x xC_\lambda(x,N)=-Nv_b.
\tag{4}
\]

For example, the fundamental zero-rapidity map is translation to the right on observables, so its correlation is supported at $x=-N$, fixing the sign. Equation (4) uses the full transformation at every iteration; it does not replace its one-spin compression by a Markov kernel.

## Absence of an invariant residual

All real-rapidity boundary transformations commute. Their exact spin exchange identity implies the rectangle cocycle

\[
(I-\Theta_c)B_\lambda=(I-\Theta_\lambda)B_c,
\qquad \Theta_c=\theta_{c-1/2,0}.
\tag{5}
\]

Indeed applying a spatial difference to the two sides gives zero by commutation. The remaining centered spatially invariant physical $L^2$ vector is zero. All terms are fixed-parameter quasilocal vectors, so the identity also holds in susceptibility.

Let $P_\lambda$ be the invariant projection of $\Theta_\lambda$. Commuting unitaries commute with this projection, and $\Theta_cS^z=S^z$ in susceptibility. Applying $P_\lambda$ to (5) therefore gives

\[
(I-\Theta_c)P_\lambda d_\lambda=0
\quad\text{for every allowed }c.
\tag{6}
\]

The [large-carrier weak limit](residual-carrier-spectrum.md#a-large-carrier-weak-limit), on the physical spin-one sector, is

\[
\Theta_c\rightharpoonup -\frac13I+\frac43P_S.
\tag{7}
\]

Thus a vector fixed by every $\Theta_c$ lies in the physical spin subspace. But $P_\lambda d_\lambda$ is orthogonal to that subspace: $d_\lambda\perp S^z$ by (2), and $P_\lambda S^z=S^z$. Consequently

\[
\boxed{
P_\lambda B_\lambda=v_bS^z,\qquad
P_\lambda d_\lambda=0,\qquad
d_\lambda\in\overline{\operatorname{Ran}(I-\Theta_\lambda)}.
}
\tag{8}
\]

No assumption about the entire invariant space of the single map $\Theta_\lambda$ is needed. The cocycle forces the invariant part of this particular height to be invariant under the whole comparison family.

The mean ergodic theorem now gives

\[
\left\|\sum_{r=0}^{N-1}\Theta_\lambda^r d_\lambda\right\|_0^2=o(N^2)
\quad(N\to\infty)
\tag{9}
\]

at each fixed $(b,\lambda)$. The same continuity and unitarity calculation as for the zero-rapidity carrier yields the exact centered second moment

\[
4\sum_x(x+Nv_b)^2C_\lambda(x,N)
=4\left\|\sum_{r=0}^{N-1}\Theta_\lambda^r d_\lambda\right\|_0^2.
\tag{10}
\]

Because $C_\lambda$ need not be positive, (10) is not a spatial operator-tail estimate.

## A pair with zero drift

Put $\Theta_\pm=\Theta_{\pm\lambda}$ and define

\[
\Phi=\Theta_+\Theta_-^{-1},\qquad
H_x=B_{+,x}-\Phi B_{-,x}.
\tag{11}
\]

The rectangle cocycle between $\Theta_+$ and $\Theta_-$ gives the equivalent formula

\[
\boxed{H_x=\Theta_-^{-1}(B_{+,x}-B_{-,x}).}
\tag{12}
\]

For every commuting spin-conserving charge flow $\mathcal D_Q=i[Q,\cdot]$, with the current convention $\mathcal D_QS_x^z=J_{Q,x-1}-J_{Q,x}$, direct subtraction gives

\[
\boxed{
(\Phi-I)S_x^z=H_{x+1}-H_x,
\qquad
\mathcal D_QH_{x+1}=(I-\Phi)J_{Q,x}.
}
\tag{13}
\]

At zero momentum, $\Phi S^z=S^z$ and the two carrier overlaps in (2) agree. Hence

\[
(S^z,H)_0=0.
\tag{14}
\]

The comparison cocycle also survives the ratio:

\[
\begin{aligned}
(I-\Theta_c)H
&=(I-\Theta_+)B_c-\Phi(I-\Theta_-)B_c\\
&=(I-\Phi)B_c.
\end{aligned}
\tag{15}
\]

Projecting onto the invariant space of $\Phi$ and repeating (6)–(8) proves

\[
\boxed{
P_{\ker(I-\Phi)}H=0,\qquad
H\in\overline{\operatorname{Ran}(I-\Phi)}.
}
\tag{16}
\]

This pair is exactly centered for every auxiliary size, without any arithmetic condition on $v_b$. It also preserves spatial reflection. Indeed the [inverse identity](boundary-spin-transform.md#two-sided-automorphism) $\Theta_\lambda^{-1}=\mathsf R\Theta_{-\lambda}\mathsf R$ gives

\[
\boxed{\mathsf R\Phi\mathsf R=\Phi.}
\tag{17}
\]

Its spin correlation $C_\Phi(x,N)=\tau(\Phi^N(S_x^z)S_0^z)$ is therefore even in $x$. Equations (13)–(16) give

\[
4\sum_x xC_\Phi(x,N)=0,
\qquad
4\sum_x x^2C_\Phi(x,N)
=4\left\|\sum_{r=0}^{N-1}\Phi^rH\right\|_0^2=o(N^2).
\tag{18}
\]

## A primitive uniform near zero momentum

Use the common anchored-pattern fiber Hilbert space and the continuity multiplier $d(k)=e^{-ik}-1$. Write $B_\lambda(k)$ for the bond height $B_{\lambda,x+1}$, so that

\[
\mathcal D_Q(k)B_\lambda(k)=(I-\Theta_\lambda(k))J_Q(k),
\qquad
\mathcal D_Q(k)S^z(k)=d(k)J_Q(k).
\]

For a single probe define, near $k=0$,

\[
U_\lambda(k)=e^{-iv_bk}\Theta_\lambda(k),
\qquad
a_v(k)=\frac{e^{-ivk}-1}{e^{-ik}-1},\quad a_v(0)=v,
\]

\[
h_\lambda(k)=e^{-iv_bk}B_\lambda(k)-a_{v_b}(k)S^z(k).
\tag{19}
\]

The quotient has a removable singularity at zero. If $v_b$ is an integer, this is the physical moving-frame height, with $a_{v_b}(k)=\sum_{j=0}^{v_b-1}e^{-ijk}$. For noninteger $v_b$, (19) is a local-in-momentum unitary phase centering and an admissible fiber vector; no noninteger lattice automorphism is asserted. The exact current identity is still

\[
\boxed{\mathcal D_Q(k)h_\lambda(k)=(I-U_\lambda(k))J_Q(k).}
\tag{20}
\]

For the opposite-rapidity pair take instead $U(k)=\Phi(k)$ and $h(k)=H_{x+1}(k)$; equation (20) then follows directly from (13), with no phase centering or spin subtraction.

At fixed finite parameters, the fiber unitaries are strongly continuous in $k$. For a finite Pauli input, exponential physical $L^2$ tails make the fiber expansion continuous after the polynomial support factor is summed. Isometry and density extend this to every fixed fiber vector. The same applies at any fixed real rapidity; the finite auxiliary transfer has a strictly positive absorption rate there. Inverses and finite products preserve strong continuity. The height vectors in (19) and (11) are continuous by the same tail estimate.

For either choice, define

\[
w_n(u)=\frac1n\sum_{r=0}^{n-2}(n-1-r)u^r,
\qquad
b_n(k)=w_n(U(k))h(k),
\qquad
J_n(k)=\frac1n\sum_{r=0}^{n-1}U(k)^rJ_Q(k).
\tag{21}
\]

The identity $w_n(U)(I-U)=I-n^{-1}\sum_{r<n}U^r$ gives

\[
\mathcal D_Q(k)b_n(k)=J_Q(k)-J_n(k).
\tag{22}
\]

Equations (8) and (16) say that $h(0)$ is in the closure of $\operatorname{Ran}(I-U(0))$. The [uniform mean-ergodic lemma](difference-current-fejer.md#an-exact-moving-frame-removes-the-primitive-uniformity-gap) therefore applies:

\[
\boxed{
\sup_{|k|\leq\eta_n}\frac{\|b_n(k)\|_k^2}{n^2}\longrightarrow0
\quad\text{for every }\eta_n\downarrow0.
}
\tag{23}
\]

For completeness, choose one fixed $y$ with $\|h(0)-(I-U(0))y\|<\varepsilon$. Since $\|w_n(U)/n\|\leq1/2$, the left side before squaring is bounded by

\[
\frac12\|h(k)-h(0)\|+\frac\varepsilon2
+\frac12\|(U(k)-U(0))y\|+\frac{2\|y\|}{n}.
\]

Taking $n\to\infty$ and $k\to0$, then $\varepsilon\downarrow0$, proves (23). There is no restriction on $n\eta_n$.

## What averaging still requires

The exact gauge (22) and the current variational principle give

\[
zG_Q(k,z)\leq z^2\|b_n(k)\|_k^2+\|J_n(k)\|_k^2.
\tag{24}
\]

Thus either fixed real-rapidity construction can replace the zero-rapidity probe in the [difference-current reduction](difference-current-fejer.md), provided its own momentum-uniform current Fejér estimate is proved. Equations (8), (16), and (23) supply the primitive part only. They do not bound $\|J_n(k)\|_k^2$ by $C/n$ and do not establish bounded density of the current spectral measure near the unit phase.

The ratio has a further parameter restriction relevant to the fundamental Trotter construction: $\Phi_{\lambda=0}=I$. At fixed $b$, the fiber action depends strongly continuously on $\lambda$ near zero. This follows from fixed-interval continuity and the exponential absorption bound uniform on a compact rapidity interval. For any fixed nonzero current vector $J$ and any fixed $n$,

\[
\frac1n\sum_{r=0}^{n-1}\Phi_\lambda(0)^rJ\longrightarrow J
\quad(\lambda\to0).
\tag{25}
\]

Consequently a bound $\|n^{-1}\sum_{r<n}\Phi_\lambda(0)^rJ\|^2\leq C/n$, valid for every $n\geq2$ and all sufficiently small nonzero $\lambda$, cannot have a finite constant $C$ independent of $\lambda$. Taking $\lambda\to0$ at each fixed $n$ would give $n\|J\|^2\leq C$ for every $n$. If the optimal constants are finite at each fixed $\lambda$, they must diverge as $\lambda\to0$.

For $b=1$, the pair is precisely the [symmetric fundamental step](critical-transform-product.md) $\Phi_\lambda=T_{-2\lambda}$, whose physical-time tangent is $-4\delta_H$. The controlled critical-time product sends $\lambda$ to zero while the number of factors diverges. The fixed-parameter primitive theorem (23) and the no-atom result (16) do not by themselves control that simultaneous limit. They give an exact centered averaging route and isolate its remaining current-spectrum and parameter-uniformity problems.
