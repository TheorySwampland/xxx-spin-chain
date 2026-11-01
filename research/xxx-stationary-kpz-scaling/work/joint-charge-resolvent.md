# Joint charge resolvent and difference-flow freezing

Date: 2026-10-29. Status: exact commuting spectral identities and comparison criteria, not independently reviewed. No numerical computation was performed.

The physical Hamiltonian and the dressed-normalized giant charge commute. Their scalar spin resolvents can therefore be compared through a positive joint spectral measure. The exact comparison gains two external momentum factors and only asks for cancellation between two filtered current energies. A stronger sufficient condition is freezing of the difference-charge flow on the spin source; that condition is equivalent to one bounded, positive resolvent defect. Neither condition is proved to vanish here.

## Joint spectral setting

Use the normalization in [the charge kernel note](giant-local-charge-kernel.md), with the dressed factor included:

\[
K_a=\frac{Q_a}{2a^3\gamma_a},\qquad
\gamma_a=\frac43-\frac1{3a^2},\qquad D_a=H-K_a.
\]

Write the commuting selfadjoint Liouvillians on the tracial operator Hilbert space as

\[
A=\delta^{-3}[H,\cdot],\qquad
B=\delta^{-3}[K_a,\cdot],\qquad
\Delta=A-B=\delta^{-3}[D_a,\cdot].
\tag{1}
\]

The identities below hold exactly in finite volume. They also hold for the joint spectral measure of the commuting infinite-volume flows whenever that representation is used. Let $v$ be a spin source, with joint spectral measure $\mu_v(d\omega,d\nu)$ and mass $m=\|v\|_2^2$. Define the real scalar resolvents

\[
R_A(z)=\operatorname{Re}(v,(z-iA)^{-1}v)
=\int\frac{z}{z^2+\omega^2}\,d\mu_v,
\]

\[
R_B(z)=\int\frac{z}{z^2+\nu^2}\,d\mu_v,
\qquad z>0.
\tag{2}
\]

If $\mu_v$ is symmetric under $(\omega,\nu)\mapsto(-\omega,-\nu)$, the real part in (2) is redundant. No stronger symmetry is used.

## Exact scalar cancellation

Introduce the bounded double filter

\[
V_z=[(z^2+A^2)(z^2+B^2)]^{-1/2},\qquad b=V_zv.
\]

The positive-variable Stieltjes divided difference gives

\[
\boxed{
R_A(z)-R_B(z)
=-z\int
\frac{(\omega-\nu)(\omega+\nu)}
{(z^2+\omega^2)(z^2+\nu^2)}\,d\mu_v
=-z\operatorname{Re}((A-B)b,(A+B)b).
}
\tag{3}
\]

In particular,

\[
R_A(z)-R_B(z)
=z\big(\|Bb\|_2^2-\|Ab\|_2^2\big).
\tag{4}
\]

The scalar condition is cancellation of the cross pairing in (3), or equality of the two energies in (4). It does not require the filtered generator difference to tend to zero in norm.

Both filtered factors have an exact uniform bound. Put

\[
E_\pm=z^2\|(A\pm B)b\|_2^2.
\]

The identities

\[
(z^2+\omega^2)(z^2+\nu^2)-z^2(\omega\pm\nu)^2
=(\omega\nu\mp z^2)^2
\]

imply

\[
\boxed{
0\leq E_\pm\leq m,\qquad
|z(R_A-R_B)|\leq\sqrt{E_-E_+}.
}
\tag{5}
\]

This is a bounded comparison even when the unfiltered generator norms diverge.

The cancellation can also be written without unbounded frequencies. Set $\theta_\omega=\arctan(\omega/z)$. Then

\[
z(R_A-R_B)
=-\int\sin(\theta_\omega-\theta_\nu)
\sin(\theta_\omega+\theta_\nu)\,d\mu_v.
\tag{6}
\]

Only the signed average of this bounded product must vanish for scalar matching. Joint sign symmetry does not force that average to vanish: both sine factors reverse sign under the symmetry, so their product does not.

There is also a useful positive sufficient defect which forgets the signs of the frequencies:

\[
E_{\rm abs}=z^2\int
\frac{(|\omega|-|\nu|)^2}
{(z^2+\omega^2)(z^2+\nu^2)}\,d\mu_v,
\qquad
\boxed{|z(R_A-R_B)|\leq\sqrt{mE_{\rm abs}}.}
\tag{7}
\]

This follows by factoring $\omega^2-\nu^2$ using absolute values and applying the same bound as in (5). It vanishes on both $\nu=\omega$ and $\nu=-\omega$. For example, a symmetric measure supported on $\nu=-\omega\ne0$ has identical scalar resolvents but need not have a small signed difference-charge defect. Thus norm matching of the two flows is strictly stronger than the required scalar comparison.

## Two momentum factors and the mixed current identity

For a normalized momentum spin source $q_k$, define currents using the exact continuity conventions

\[
[H,q_k]=d_kj_H(k),\qquad
[K_a,q_k]=d_kj_K(k),\qquad |d_k|=2|\sin(k/2)|.
\tag{8}
\]

Any factor of two from using Pauli rather than spin density is included in these current definitions. Commutativity gives the compatibility identity

\[
[H,j_K(k)]=[K_a,j_H(k)],\qquad d_k\ne0.
\tag{9}
\]

Applying (8) to (3) yields the exact filtered-current comparison

\[
\boxed{
R_A(k,z)-R_B(k,z)
=z\delta^{-6}|d_k|^2
\left[
\|V_zj_K(k)\|_k^2-
\|V_zj_H(k)\|_k^2
\right].
}
\tag{10}
\]

Equivalently it is $-z\delta^{-6}|d_k|^2$ times the real pairing of $V_z(j_H-j_K)$ with $V_z(j_H+j_K)$. Cross terms cancel in the real pairing. Equation (9) confirms that both currents are differentiated by the same commuting spectral calculus; it does not provide a further automatic cancellation of (10).

At $k=\delta^2p$, the prefactor $\delta^{-6}|d_k|^2$ is asymptotic to $\delta^{-2}p^2$. Thus the exact scalar target is an $o(\delta^2)$ difference of the two double-filtered current energies, with the external $p^2$ and momentum test retained. For example, the spatially averaged comparison is exactly

\[
\int\psi(p)[R_A(\delta^2p,z)-R_B(\delta^2p,z)]\,dp
=z\delta^{-6}\int\psi(p)|d_{\delta^2p}|^2
\left[\|V_zj_K\|^2-\|V_zj_H\|^2\right]dp.
\tag{11}
\]

No pointwise current limit is required if this averaged expression tends to zero. At $k=0$, both spin sources are conserved and their resolvents coincide exactly. Divergence of an instantaneous generator norm does not determine (11), because the two filters suppress its high-frequency part.

## Difference-flow freezing

Since $A$ and $B$ commute,

\[
\boxed{
(e^{itA}-e^{itB})v
=e^{itB}(e^{it\Delta}-I)v,
\qquad
\|(e^{itA}-e^{itB})v\|_2
=\|(e^{it\Delta}-I)v\|_2.
}
\tag{12}
\]

The last equality concerns norms; the unitary factor must not be dropped from a scalar matrix element. A sufficient comparison criterion is therefore freezing of the difference-charge flow on $v$.

That freezing has a bounded positive resolvent characterization. Define

\[
\boxed{
\rho_\Delta(z)
=m-z\operatorname{Re}(v,(z-i\Delta)^{-1}v)
=\int\frac{(\omega-\nu)^2}{z^2+(\omega-\nu)^2}\,d\mu_v.
}
\tag{13}
\]

It obeys the exact identity

\[
\int_0^\infty ze^{-zt}
\|(e^{it\Delta}-I)v\|_2^2\,dt
=2\rho_\Delta(z).
\tag{14}
\]

For every finite $T$,

\[
\boxed{
\sup_{|t|\leq T}\|(e^{it\Delta}-I)v\|_2^2
\leq(4+z^2T^2)\rho_\Delta(z).
}
\tag{15}
\]

To prove (15), use $|e^{itd}-1|^2\leq\min(4,t^2d^2)$ and

\[
\min(4,t^2d^2)\leq(4+z^2t^2)\frac{d^2}{z^2+d^2}.
\]

Conversely, uniform freezing on every bounded time interval implies $\rho_\Delta(z)\to0$ by (14), splitting off the uniformly bounded Laplace tail. Hence, for a bounded-norm source family, freezing uniformly on compact times is equivalent to $\rho_\Delta(z)\to0$ at one fixed $z>0$. The same conclusion then holds at every $z>0$.

Cauchy–Schwarz in the Laplace integral gives the scalar comparison bound

\[
\boxed{
|R_A(z)-R_B(z)|
\leq\|v\|_2\int_0^\infty e^{-zt}
\|(e^{it\Delta}-I)v\|_2\,dt
\leq\frac{\sqrt{2m\rho_\Delta(z)}}{z}.
}
\tag{16}
\]

For a momentum spin source, (8) makes the positive freezing defect a concrete current resolvent:

\[
\boxed{
\rho_\Delta(k,z)
=\delta^{-6}|d_k|^2
\left\|(z^2+\Delta^2)^{-1/2}
[j_H(k)-j_K(k)]\right\|_k^2.
}
\tag{17}
\]

Thus a difference-current identity or cancellation need only control this filtered norm. Its unfiltered norm may diverge. For packet sources or nonnegative momentum averages, positivity and Cauchy–Schwarz give the corresponding averaged form of (16).

## Remaining estimate

Equations (10)–(11) are the weakest exact scalar criteria obtained here: a signed difference of two filtered current energies may vanish even when the difference flow does not freeze. Equations (13)–(17) give a stronger positive target that would prove both flow comparison on the source and scalar resolvent comparison. They apply along any specified diagonal sequence of $(\delta,a)$ or iterated limit.

No estimate in this note proves either target tends to zero for the XXX charges. Dressed matching, commutativity, the mixed Ward identity, and the static ultraviolet calculation do not by themselves control these frequency-filtered quantities. A microscopic difference-current representation with a useful resolvent bound would establish the freezing route; cancellation of the weaker energy difference (11) would also suffice for the scalar route.

The subsequent [mixed-flow source network](mixed-flow-source-network.md) represents the actual joint fundamental/giant covariance by a finite auxiliary sorting network with both spin-$1/2$ and giant factors. Its controlled time discretization makes a signed Laplace difference of source-weighted network traces equivalent to the scalar comparison. It retains the weaker target rather than imposing difference freezing, but does not yet estimate that difference as the fundamental sector grows.
