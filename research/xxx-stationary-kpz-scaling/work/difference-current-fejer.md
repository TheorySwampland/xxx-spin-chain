# A Fejér criterion for the difference current

Date: 2026-10-29. Status: exact conditional transport reduction, not independently reviewed. No numerical computation was performed.

Let $D_a=H-Q_a/(2a^3\gamma_a)$, with $\gamma_a=(4a^2-1)/(3a^2)$, and fix a finite zero-rapidity probe size $b>1$. A bounded near-unit spectral density of the difference current under $\theta_b$ would be enough to improve its zero-momentum Abel response to $o(z^{-1/3})$. The primitive need not have a quantitative decay rate: the established absence of an invariant residual component supplies the required little-o estimate.

An exact moving frame also makes the little-o primitive bound uniform as physical momentum tends to zero. This uses strong continuity of the fixed-probe momentum-fiber unitaries and a range-closure argument, with no quantitative spectral rate. The remaining critical hypothesis is a momentum-uniform Fejér bound for the moving difference current; it is not proved here.

## Current average and residual primitive

Write $\mathcal D_a=i[D_a,\cdot]$, $J=j_{D_a}$, $\Theta=\theta_{b,0}$, and $B=B_{b,0;1}^z$, with the anchor chosen so that

\[
\mathcal D_a B=(I-\Theta)J.
\]

For $n\geq2$, define

\[
J_n=\frac1n\sum_{r=0}^{n-1}\Theta^rJ,
\qquad
b_n=\frac1n\sum_{r=0}^{n-2}(n-1-r)\Theta^rB.
\]

The exact height identity gives $J-J_n=\mathcal D_a b_n$. At zero physical momentum, put $\chi_b=(b^2-1/4)/3$ and subtract the conserved-spin component:

\[
b_n^\perp=b_n-2\chi_b(n-1)S^z.
\tag{1}
\]

The [residual-carrier spectral calculation](residual-carrier-spectrum.md) proves that $B-4\chi_bS^z$ has no invariant component under $\Theta$ at each fixed $b>1$. The normalized triangular averaging multiplier is bounded by $1/2$ and tends to zero at every spectral phase other than one. Dominated spectral convergence therefore proves

\[
\boxed{\|b_n^\perp\|_0^2=o(n^2).}
\tag{2}
\]

This is a statement about the spatial transformation $\Theta$ and is independent of the choice of commuting charge flow. In particular $\mathcal D_a b_n^\perp=J-J_n$ still holds.

## A sufficient zero-momentum spectral condition

Let $\mu_{a,b}$ be the positive spectral measure of $\Theta$ in the current vector $J$. Then

\[
\|J_n\|_0^2
=\int_{-\pi}^{\pi}
\left|\frac{1-e^{in\vartheta}}{n(1-e^{i\vartheta})}\right|^2
\mu_{a,b}(d\vartheta).
\tag{3}
\]

A sufficient condition is

\[
\boxed{\|J_n\|_0^2\leq\frac{C_{a,b}}n
\qquad(n\geq2).}
\tag{4}
\]

Equivalently, up to constants, the measure has at most linear mass near the unit phase: $\mu_{a,b}([-r,r])\leq C_{a,b}r$ for small $r$. The forward implication follows from the lower bound on the averaging kernel for $|\vartheta|\leq1/n$; the reverse follows by dividing the complement into dyadic intervals and using the bound $C/(n^2\vartheta^2)$. A bounded spectral density near that phase is sufficient but is stronger than the local-mass condition.

The [current variational identity](mixed-current-source-gram.md#positive-current-variational-principle), applied to (1), gives

\[
zG_{D_a}(0,z)
\leq z^2\|b_n^\perp\|_0^2+\|J_n\|_0^2.
\tag{5}
\]

Write $\|b_n^\perp\|_0^2=n^2\epsilon_n$, where $\epsilon_n\to0$. Choose $n=z^{-2/3}L(z)$, rounded to an integer, where $L(z)\to\infty$ sufficiently slowly that $L(z)^2\epsilon_n\to0$. Such a choice follows directly from (2). Equations (4)–(5) prove

\[
\boxed{G_{D_a}(0,z)=o(z^{-1/3})\qquad(z\downarrow0).}
\tag{6}
\]

Thus a strict power improvement is unnecessary. The little-o primitive estimate and the order-$1/n$ current average would suffice. Condition (4) has not been proved for the difference current; it must not be substituted for the known fixed-lag or finite-probe source estimates.

## The momentum-dependent denominator

Let $d(k)=e^{-ik}-1$ be the continuity multiplier, and retain the same subtraction (1) in a nonzero momentum fiber. Since $\mathcal D_a S^z(k)=d(k)J(k)$, the exact identity becomes

\[
\mathcal D_a b_n^\perp(k)
=A_n(k)J(k)-J_n(k),
\qquad
A_n(k)=1-2\chi_b(n-1)d(k).
\tag{7}
\]

Its real part is at least one, hence $|A_n(k)|\geq1$. The admissible primitive $b_n^\perp(k)/A_n(k)$ therefore gives

\[
\boxed{
zG_{D_a}(k,z)
\leq
\frac{z^2\|b_n^\perp(k)\|_k^2+\|J_n(k)\|_k^2}
{|A_n(k)|^2}.
}
\tag{8}
\]

No conserved-spin subtraction has been made silently at nonzero momentum. The denominator in (8) is the exact correction to the current identity.

For normalized physical spin, the difference-flow freezing defect satisfies

\[
\boxed{
1-zR_{D_a}(k,z)
\leq
\frac{4|d(k)|^2}{|A_n(k)|^2}
\left[\|b_n^\perp(k)\|_k^2+
z^{-2}\|J_n(k)\|_k^2\right].
}
\tag{9}
\]

The zero-momentum statement (2) does not bound the primitive term in (9) on $k=\delta^2p$ with $n$ of order $\delta^{-2}$ or larger. Nor does (4) alone supply its momentum-uniform current counterpart.

## An exact moving frame removes the primitive uniformity gap

Choose a fixed allowed probe size $b>1$ for which $v_b=4\chi_b$ is an integer; $b=2$, with $v_b=5$, is one example. Define the single automorphism

\[
\Psi=\tau_{-v_b}\Theta,
\qquad
h_x=\tau_{-v_b}B_{b,0;x+1}^z
-\sum_{d=0}^{v_b-1}S_{x-d}^z.
\tag{10}
\]

The [moving-gauge identity](moving-current-gauge.md#exact-moving-density-and-current) is exact for every commuting spin-conserving charge flow:

\[
\mathcal D_a h=(I-\Psi)J,
\qquad
b_n^{\rm mov}=w_n(\Psi)h,
\qquad
J_n^{\rm mov}=\frac1n\sum_{r=0}^{n-1}\Psi^rJ,
\tag{11}
\]

where $w_n(u)=n^{-1}\sum_{r=0}^{n-2}(n-1-r)u^r$. In particular $J-J_n^{\rm mov}=\mathcal D_a b_n^{\rm mov}$ at every momentum, without the denominator in (7). At zero momentum $h(0)=B-4\chi_bS^z$, so it has no invariant component under $\Psi(0)=\Theta(0)$.

At fixed $b$, the fiber unitary $\Psi(k)$ is strongly continuous in $k$ on the common anchored-pattern Hilbert space. Indeed a finite Pauli input and its image under the fixed transformation have exponentially decaying physical tails. The polynomial support factor needed for the fiber norm is summable, so their fiber series are continuous. The same argument applies to the inverse transformation. Isometry and density extend continuity from finite patterns to every fixed fiber vector. The quasilocal vector $h(k)$ is continuous for the same reason.

Here is the elementary uniform mean-ergodic argument needed for the primitive. Suppose $U(k)$ are strongly continuous unitaries, $x(k)$ is continuous, and $x(0)\in\overline{\operatorname{Ran}(I-U(0))}$. For every $\varepsilon>0$, choose one fixed $y$ with

\[
\|x(0)-(I-U(0))y\|<\varepsilon.
\]

Since $\|w_n(U)/n\|\leq1/2$ and $w_n(U)(I-U)=I-n^{-1}\sum_{r=0}^{n-1}U^r$,

\[
\begin{aligned}
\frac1n\|w_n(U(k))x(k)\|
\leq{}&\frac12\|x(k)-x(0)\|+\frac\varepsilon2\\
&+\frac12\|(U(k)-U(0))y\|+\frac{2\|y\|}{n}.
\end{aligned}
\tag{12}
\]

The approximation vector $y$ is fixed before letting $n\to\infty$ and $k\to0$. Hence the right side tends to at most $\varepsilon/2$ along every joint sequence. Applying (12) to (11) proves

\[
\boxed{
\sup_{|k|\leq\eta_n}\frac{\|b_n^{\rm mov}(k)\|_k^2}{n^2}
\longrightarrow0
\quad\text{for every }\eta_n\downarrow0.
}
\tag{13}
\]

There is no restriction on $n\eta_n$. This statement concerns a fixed probe size; it does not give a rate uniform as $b$ grows. It is also a tracial fiber estimate, not a narrow operator-norm localization assertion for the moving observable.

## One remaining sufficient critical condition

At each fixed $a$ and one fixed integer-drift probe $b>1$, it now suffices to prove the moving-current estimate

\[
\boxed{
\|J_n^{\rm mov}(k)\|_k^2\leq\frac{C_{a,b}}n
\quad(n\geq2,\ |k|\leq k_{a,b}).
}
\tag{14}
\]

This is the Fejér condition for the phase-centered unitary $\Psi(k)$. Equivalently, it asks for uniformly linear spectral mass near its unit phase, rather than only for a fixed-momentum or fixed-lag estimate.

Take $n=\lfloor c\delta^{-2}\rfloor$, $k=\delta^2p$, and microscopic Laplace parameter $\delta^3z$. The exact gauge (11), the variational principle, and (13) give

\[
1-\delta^3z R_{D_a}(\delta^2p,\delta^3z)
\leq4|d(\delta^2p)|^2
\left[\|b_n^{\rm mov}(\delta^2p)\|^2
+\frac{\|J_n^{\rm mov}(\delta^2p)\|^2}{\delta^6z^2}\right].
\tag{15}
\]

For fixed $a,c$ and bounded $p$, the primitive term tends to zero. Under (14), the remaining term is at most $C_{a,b,P,z}/c$. Letting $c\to\infty$ proves the critical frozen resolvent at that fixed $a$.

This fixed-$a$ result does not automatically share a diagonal with the separate fixed-positive-label quantum-to-classical theorem. Freezing with uncontrolled $a$-dependent constants can require $a$ to increase very slowly, while fixed-positive-label matching can require $\xi=\delta a$ to decrease slowly. Two pointwise limit theorems alone do not guarantee a compatible corner sequence.

To state the needed condition on a diagonal already selected for quantum-to-classical matching, write

\[
\epsilon_b(n,\eta)=\sup_{|k|\leq\eta}
\frac{\|b_n^{\rm mov}(k)\|^2}{n^2}.
\]

Equation (13) says $\epsilon_b(n,\eta)\to0$ whenever $n\to\infty$ and $\eta\to0$, independently of $a$. If the moving-current estimate along the selected sequence has constants $C_{a_\delta,b}$ and applies throughout $|k|\leq P\delta^2$, it is sufficient to find $L_\delta\to\infty$ such that

\[
\boxed{
\frac{C_{a_\delta,b}}{L_\delta}\longrightarrow0,
\qquad
L_\delta^2\,
\epsilon_b(\lfloor\delta^{-2}L_\delta\rfloor,P\delta^2)
\longrightarrow0.
}
\tag{16}
\]

Then (15), with $n=\lfloor\delta^{-2}L_\delta\rfloor$, proves freezing on that same diagonal. Bounded current constants would permit a slow choice of $L_\delta$; arbitrary growing constants need additional quantitative control. Equation (16) makes this compatibility requirement visible rather than hiding it in two separate diagonal arguments.

Thus exact centering and range closure settle the qualitative momentum-uniform primitive estimate at fixed probe size. The remaining requirements are the long-lag moving-current bound and sufficient control of its parameter dependence on the selected microscopic-to-classical diagonal. The low-probe source cancellation and finite-target elimination supply possible inputs, but no full Toeplitz estimate or corner comparison is inferred here.
