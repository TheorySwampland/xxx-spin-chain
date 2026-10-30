# Rapidity averaging and a positive current gauge

Date: 2026-10-30. Status: exact Hilbert-space gauge, spectral criterion, and filter comparison, not independently reviewed. No numerical computation was performed.

Averaging commuting rapidity transformations produces a positive Markov operator with an exact current gauge. Its primitive has an unconditional squared-norm cost linear in the averaging length, instead of the elementary quadratic cost for a unitary average. The corresponding current filter, however, resolves a quadratic phase gap. It can decay more slowly than the coherent unitary average. The primitive improvement alone therefore does not establish critical-scale freezing.

The [phase calculation](nonzero-rapidity-probe.md) is the primary summary of this batch. The fixed-unitary little-o primitive is proved in [the real-rapidity primitive note](real-rapidity-average.md); the present note owns the positive average and its spectral-window tradeoff. The [opposite-rapidity height note](opposite-rapidity-height.md) checks the low Pauli-weight operator content.

## Positive average and exact height

Fix the auxiliary size $b$ and write $U_\lambda=\theta_{b-1/2,\lambda}$. Anchor the boundary height $B_\lambda$ so that, in a momentum fiber,

\[
(U_\lambda-I)q=d(k)B_\lambda,
\qquad
\delta B_\lambda=(I-U_\lambda)j,
\qquad
\delta q=-d(k)j,
\quad d(k)=e^{ik}-1.
\tag{1}
\]

Here $q=S^z$, $\delta=i[H,\cdot]$, and the physical current is normalized as in [the iterated gauge](iterated-current-gauge.md). Each $U_\lambda$ is unitary, all labels commute, and each commutes with physical time evolution.

The algebraic gauge arguments apply unchanged to any admitted commuting spin-conserving charge flow and its own spin current. In particular one may replace $\delta$ by $i[D_a,\cdot]$ and $j$ by the corrected difference current $j_{D_a}$.

Let $\rho$ be a probability measure of compact rapidity support and define

\[
C_\rho=\int U_\lambda\,d\rho(\lambda),
\qquad P_\rho=C_\rho^*C_\rho,
\qquad L_\rho=I-P_\rho.
\tag{2}
\]

Then $0\leq P_\rho\leq I$ in the Hilbert-space sense. It is also a completely positive, unital, trace-preserving map: it averages the automorphisms $U_\lambda^{-1}U_\mu$. Its restriction to every momentum fiber is a contraction.

The common Euler velocity is $v_b=4(b^2-1/4)/3$, independent of rapidity. Multiplying every fiber operator by the same comoving phase $e^{-iv_bk}$ leaves $P_\rho$ unchanged. Thus the positive construction is compatible with Euler centering and is also definable globally without introducing a fractional lattice translation.

Define

\[
\boxed{
G_\rho=\frac12\iint
(U_\lambda^*-U_\mu^*)(B_\mu-B_\lambda)
\,d\rho(\lambda)d\rho(\mu).
}
\tag{3}
\]

Symmetrization shows that this equals $\iint U_\lambda^*(B_\mu-B_\lambda)d\rho d\rho$. Applying (1) proves the exact identities

\[
\boxed{
(P_\rho-I)q=d(k)G_\rho,
\qquad \delta G_\rho=L_\rho j.
}
\tag{4}
\]

All label differences have zero conserved-spin projection at zero momentum, since $(S^z,B_\lambda)_0=(b^2-1/4)/3$ is independent of $\lambda$.

## Explicit static cost and Dirichlet factor

Put

\[
\mathcal A_\rho(k)=\iint
\|B_\mu(k)-B_\lambda(k)\|_k^2\,d\rho(\lambda)d\rho(\mu).
\]

For any fiber vector $X$, equation (3) and Cauchy–Schwarz give

\[
\begin{aligned}
|(G_\rho,X)|^2
&\leq\frac{\mathcal A_\rho(k)}4
\iint\|(U_\lambda-U_\mu)X\|^2d\rho d\rho\\
&=\frac{\mathcal A_\rho(k)}2(X,L_\rho X).
\end{aligned}
\tag{5}
\]

Consequently there is a vector $F_\rho$ such that

\[
\boxed{
G_\rho=L_\rho^{1/2}F_\rho,
\qquad \|F_\rho\|_k^2\leq\mathcal A_\rho(k)/2.
}
\tag{6}
\]

This is a source-specific Dirichlet estimate. No spectral gap or mixing assumption is used.

The static cost is explicit. Write $c_b=b^2-1/4$, $D_\lambda=b^2+\lambda^2$, $r_\lambda=1-D_\lambda^{-1}$, and

\[
\mathscr P_r(k)=\frac{1-r^2}{1-2r\cos k+r^2}.
\]

The exact mixed carrier covariance gives

\[
\boxed{
\|B_\mu(k)-B_\lambda(k)\|_k^2
=\frac{c_b-\kappa_{bb}(\lambda-\mu)}3
\big[\mathscr P_{r_\lambda}(k)+\mathscr P_{r_\mu}(k)\big].
}
\tag{7}
\]

Its maximum occurs at $k=0$ and equals

\[
\frac23(D_\lambda+D_\mu-1)
[c_b-\kappa_{bb}(\lambda-\mu)].
\tag{8}
\]

Thus $\mathcal A_\rho(k)\leq\mathcal A_\rho(0)$ uniformly in momentum. The finite Racah kernel in (7) is the one derived in [the mixed-spin calculation](mixed-spin-kernel.md).

## Linear primitive cost

For $N\geq1$, define

\[
J_N=\frac1N\sum_{r=0}^{N-1}P_\rho^rj,
\qquad
b_N=\frac1N\sum_{r=0}^{N-2}(N-1-r)P_\rho^rG_\rho.
\]

Equation (4) telescopes to

\[
\boxed{j-J_N=\delta b_N.}
\tag{9}
\]

For $0\leq p\leq1$, the primitive polynomial is

\[
h_N(p)=\frac1N\sum_{r=0}^{N-2}(N-1-r)p^r
=\frac{1-N^{-1}\sum_{r=0}^{N-1}p^r}{1-p}.
\]

It obeys $h_N(p)\leq\min((N-1)/2,(1-p)^{-1})$, whence

\[
(1-p)h_N(p)^2\leq\frac{N-1}{2}.
\]

Combining this with (6) proves the unconditional bound

\[
\boxed{
\sup_k\|b_N(k)\|_k^2
\leq\frac{N-1}{4}\mathcal A_\rho(0).
}
\tag{10}
\]

The density gauge remains bounded as well:

\[
q_N:=\frac1N\sum_{r=0}^{N-1}P_\rho^rq
=q+d(k)b_N,
\qquad \|q_N(k)\|_k\leq\|q(k)\|_k=\frac12.
\tag{11}
\]

A resolvent version avoids choosing an integer averaging length. For $\varepsilon>0$ set

\[
J_\varepsilon=\varepsilon(\varepsilon+L_\rho)^{-1}j,
\qquad b_\varepsilon=(\varepsilon+L_\rho)^{-1}G_\rho.
\]

Then

\[
\boxed{
j-J_\varepsilon=\delta b_\varepsilon,
\qquad
\sup_k\|b_\varepsilon(k)\|_k^2
\leq\frac{\mathcal A_\rho(0)}{8\varepsilon}.
}
\tag{12}
\]

The bound uses $\sup_{\ell\geq0}\ell/(\varepsilon+\ell)^2=1/(4\varepsilon)$. The corresponding density $\varepsilon(\varepsilon+L_\rho)^{-1}q$ is again a contraction of $q$. Generator-domain passage follows from closedness of $\delta$ and commutation with the bounded filters.

## What current decay requires

Let $\nu_j$ be the spectral measure of $L_\rho$ on the current, supported on $[0,1]$. Then

\[
\boxed{
\|J_N\|^2
=\int_0^1
\left[\frac{1-(1-\ell)^N}{N\ell}\right]^2d\nu_j(\ell),
}
\tag{13}
\]

with the bracket defined to be one at $\ell=0$. In particular,

\[
\|J_N\|^2
\leq\nu_j([0,\eta])+
\frac{\|j\|^2}{N^2\eta^2}.
\tag{14}
\]

For a varying family of parameters and bounded current norms, (13) tends to zero if and only if

\[
\boxed{
\nu_j([0,c/N])\longrightarrow0
\quad\text{for every fixed }c>0.
}
\tag{15}
\]

Necessity follows because the bracket at $c/N$ tends to $(1-e^{-c})/c>0$. For sufficiency split at $c/N$, then let $c\to\infty$. A bound $\nu_j([0,\eta])\leq C\eta^\alpha$ gives squared current norm $O(N^{-\alpha})$ for $0<\alpha<2$, by integrating the bound $\min(1,(N\ell)^{-2})$. The constants and the spectral-window estimate must be uniform in any auxiliary-size limit being used.

The joint spectral theorem makes the parameter dependence explicit. If $U_\lambda$ has joint character $e^{i\phi_\lambda}$, then

\[
\boxed{
\ell=1-\left|\int e^{i\phi_\lambda}d\rho(\lambda)\right|^2
=\frac12\iint|e^{i\phi_\lambda}-e^{i\phi_\mu}|^2d\rho d\rho.
}
\tag{16}
\]

Continuous rapidity averaging suppresses a mode only when its phase varies across the label distribution. A common phase $e^{i\beta}$ for every label has $\ell=0$, even when $\beta\ne0$. Thus parameter averaging does not by itself remove the unresolved common-phase sector, and Euler centering does not change this fact.

## Paired rapidities and the squared phase

For $\rho=(\delta_\lambda+\delta_{-\lambda})/2$, put

\[
\Phi=U_\lambda U_{-\lambda}^{-1},
\qquad g_\Phi=U_{-\lambda}^{-1}(B_\lambda-B_{-\lambda}).
\]

Then

\[
(\Phi-I)q=d(k)g_\Phi,
\qquad \delta g_\Phi=(I-\Phi)j,
\]

\[
\boxed{
P_\rho=\frac{2I+\Phi+\Phi^*}{4},
\qquad G_\rho=\frac{(I-\Phi^*)g_\Phi}{4},
\qquad I-P_\rho=\frac{(I-\Phi)^*(I-\Phi)}4.
}
\tag{17}
\]

Thus a relative phase $\vartheta$ produces $p=\cos^2(\vartheta/2)$ and $\ell=\sin^2(\vartheta/2)$. The exact primitive bound specializes to

\[
\|b_N\|^2\leq\frac{N-1}{8}\|g_\Phi\|^2,
\qquad
\|g_\Phi\|_0^2
=\frac23[2(b^2+\lambda^2)-1]
[c_b-\kappa_{bb}(2\lambda)].
\tag{18}
\]

The positive evolution has a simple exact random-clock representation:

\[
\boxed{
P_\rho^N
=4^{-N}\sum_{r=-N}^N\binom{2N}{N+r}\Phi^r.
}
\tag{19}
\]

The clock has mean zero and variance $N/2$. This identity changes the clock along an existing commuting charge flow; it introduces no physical-time noise assumption.

The distinction from a deterministic symmetric product is exact. Let $X_b(u)$ denote the rapidity charge and $\mathcal L_Q=[Q,\cdot]$. Since $\partial_uU_u=-i\mathcal L_{X_b(u)}U_u$, define $\Gamma_\pm=\int_0^{\pm\lambda}X_b(u)du$ and $\Gamma_{e,o}=(\Gamma_+\pm\Gamma_-)/2$. Then

\[
\frac{U_\lambda+U_{-\lambda}}2
=U_0e^{-i\mathcal L_{\Gamma_e}}\cos(\mathcal L_{\Gamma_o}),
\]

\[
U_\lambda U_{-\lambda}=U_0^2e^{-2i\mathcal L_{\Gamma_e}},
\qquad P_\rho=\cos^2(\mathcal L_{\Gamma_o}).
\tag{20}
\]

At fixed $b$, $\Gamma_o=\lambda X_b(0)+O(\lambda^3)$ and $\Gamma_e=\lambda^2X_b'(0)/2+O(\lambda^4)$ in the ordinary local charge expansion. The deterministic product cancels the first rapidity-charge phase. The positive paired average instead damps its square. A nonsymmetric label law retains its mean linear charge phase in $C_\rho$; forming $C_\rho^*C_\rho$ removes the common phase and retains phase variation. No uniform giant-label Taylor expansion is asserted here.

## Explicit spectral tradeoff

The positive filter sees $|\vartheta|\lesssim N^{-1/2}$, whereas the coherent Cesàro filter of $\Phi$ sees $|\vartheta|\lesssim N^{-1}$. If the current's relative-phase spectral measure has a bounded nonzero density at zero, coherent squared current norm is of order $N^{-1}$ and positive squared current norm is of order $N^{-1/2}$.

For an exact example, take uniform phase measure on $[-\pi,\pi]$ and the unit vector $J=1$. Then

\[
\left\|\frac1N\sum_{r=0}^{N-1}e^{ir\vartheta}J\right\|^2
=\frac1N,
\qquad
(J,P^mJ)=\frac{\binom{2m}{m}}{4^m}.
\]

Consequently,

\[
\boxed{
\left\|\frac1N\sum_{r=0}^{N-1}P^rJ\right\|^2
\sim\frac{8(\sqrt2-1)}{3\sqrt\pi}\,N^{-1/2}.
}
\tag{21}
\]

Indeed the squared norm is the double sum of the displayed moments divided by $N^2$, and its leading constant is $\pi^{-1/2}\int_0^1\int_0^1(x+y)^{-1/2}dxdy$. This example concerns the filter mechanism; it is not a claimed XXX spectral law.

The tradeoff matters in a critical comparison. Here let $a$ denote the size used in the corrected difference current $D_a$; the probe size $b$ and its rapidity law remain fixed. If available conditional estimates entered a freezing bound as

\[
\delta^4N^{4/3}+\delta^{-2}a/N,
\]

their balance would be $O((\delta a)^{4/7})$. Replacing those estimates by the positive-filter costs

\[
\delta^4N+\delta^{-2}a/\sqrt N
\]

instead gives an optimized bound of order $a^{2/3}$, with no small-$\delta$ gain. This compares the consequences of the indicated bounds; it does not show that the actual positive-filter error stays large. An improved joint rapidity spectral-window estimate could change that conclusion. The current and primitive hypotheses, including their uniformity along the selected microscopic-to-classical diagonal, remain additional inputs in either comparison.

The established benefit is the exact gradient factor and the linear primitive cost (10)–(12), with explicit static constants. The unresolved input remains current spectral mass in the label-dependent window (15)–(16). Positivity, a comoving frame, and cancellation of an odd coherent phase do not provide that mass estimate. The complementary [opposite-rapidity height calculation](opposite-rapidity-height.md) shows that this construction also retains a nonzero low-weight height at nonzero momentum; dispersion tuning does not remove that source sector.
