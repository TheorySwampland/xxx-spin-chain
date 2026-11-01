# A packet comparison for the physical and covariant time groups

Date: 2026-11-01. Status: analytic packet and resolvent comparison, not independently reviewed. No numerical computation was performed.

The physical and flat-frame spin-packet covariances can be compared on the cubic time scale with a spectral label much smaller than the point-frame estimate alone would require. For a packet of length $N$, a sufficient condition is

\[
\boxed{\frac{|\lambda_N|}{\sqrt N\sqrt{\log(e+N)}}\longrightarrow\infty.}
\tag{1}
\]

Under (1), the comparison holds at Ishimori time $TN^{3/2}$ and chiral time $SN$, uniformly for bounded $T,S$. It also transfers positive chiral-filtered Ishimori resolvent matrix elements at frequencies $z\asymp N^{-3/2}$ and $\eta\gtrsim N^{-1}$. The proof uses the exact covariant intertwining and the already controlled spin-packet increments, rather than estimating a common frame against the packet's growing supremum norm.

No positive $L^2$ bound on the singular current or its complementary force follows from this source comparison. Fixed giant labels $\lambda_N=\Lambda\sqrt N$ are outside (1).

## Source and exact twist distance

Use the selected unit-clock commuting groups $G_A(t),G_B(s)$ and their flat covariant groups $\mathscr U_{A,\lambda}(t),\mathscr U_{B,\lambda}(s)$ from [the frame construction](flat-frame-response.md). For a Schwartz profile define the covariant vector packet

\[
F_N(f)=\frac1{\sqrt N}\sum_{j\in\mathbb Z}f(j/N)n_j.
\tag{2}
\]

Its squared norm is $N^{-1}\sum_j|f(j/N)|^2$. By global rotation invariance its vector covariance equals the covariance of the susceptibility-normalized scalar packet $\sqrt{3/N}\sum_jf(j/N)n_j^z$.

Let $T_\theta F=F\circ D_\theta$ and choose the small representative of the angle satisfying $\lambda=\cot(\theta/2)$. Set

\[
\rho_\theta=\frac{1+2\cos\theta}{3},
\qquad
d_j=\begin{cases}j,&j\geq0,\\-j-1,&j<0.\end{cases}
\]

The fresh-spin argument at the two sides of the anchor gives

\[
\mathbb E[n_l^\alpha(D_\theta n)_j^\beta]
=\frac{\delta_{jl}\delta_{\alpha\beta}}3\rho_\theta^{d_j}.
\]

The twist itself preserves the iid law. Consequently

\[
\boxed{
\|T_\theta F_N(f)-F_N(f)\|_2^2
=\frac2N\sum_j|f(j/N)|^2(1-\rho_\theta^{d_j})
\leq C_fN\theta^2
}
\tag{3}
\]

for $|\theta|$ sufficiently small. The last inequality uses $1-\rho_\theta^m\leq Cm\theta^2$ and the finite first spatial moment of $|f|^2$. This is a mean-square packet estimate, not a deterministic support or supremum bound.

## Uniform packet increment bound

The actual time-integrated point currents of both selected groups obey the bound recorded in [the commuting-flow gauge](commuting-flow-current-gauge.md). Continuity and the sum of absolute packet-profile differences give

\[
\boxed{
\|[G_A(u)-I]F_N(f)\|_2^2+
\|[G_B(u)-I]F_N(f)\|_2^2
\leq C_f\min\left\{1,\frac{\Psi(u)}N\right\},
}
\tag{4}
\]

where one may take

\[
\Psi(u)=(1+|u|)\sqrt{\log(e+|u|)}.
\]

The harmless $1$ covers bounded times without introducing an unproved uniform short-time remainder. At large times the input is the actual $|u|\sqrt{\log(e+|u|)}$ point-current variance bound. This estimate requires no chiral Euler theorem.

All normalized spin packets have bounded $L^p$ norms uniformly in $N$ for each fixed finite $p$. The same is true after either stationary group, the twist, and the corresponding covariant unitary action. In particular a point-frame comparison, when useful, can use Hölder with these moments rather than the packet supremum norm. The argument below is stronger because it uses the exact rotation of the two time directions.

## Joint time comparison

For two profiles put

\[
C_N^{f,g}(t,s)
=\langle F_N(f),G_A(t)G_B(s)F_N(g)\rangle,
\]

\[
C_{N,\lambda}^{f,g,\mathrm{cov}}(t,s)
=\langle F_N(f),\mathscr U_{A,\lambda}(t)
\mathscr U_{B,\lambda}(s)F_N(g)\rangle.
\tag{5}
\]

The exact flat-frame intertwining is

\[
\mathscr U_{A,\lambda}(t)\mathscr U_{B,\lambda}(s)
=T_\theta G_A(t\cos\theta-s\sin\theta)
G_B(t\sin\theta+s\cos\theta)T_{-\theta}.
\tag{6}
\]

Thus (3) first compares the left covariance to the physical covariance at the rotated pair of times. To return to the original times define

\[
\Delta_A=(\cos\theta-1)t-\sin\theta\,s,
\qquad
\Delta_B=\sin\theta\,t+(\cos\theta-1)s.
\tag{7}
\]

Commutation of the physical groups and (4), followed by Cauchy–Schwarz, give the explicit result

\[
\boxed{
|C_{N,\lambda}^{f,g,\mathrm{cov}}(t,s)-C_N^{f,g}(t,s)|
\leq C_{f,g}\left[
\min\{1,|\theta|\sqrt N\}
+\min\left\{1,\sqrt{\frac{\Psi(\Delta_A)}N}\right\}
+\min\left\{1,\sqrt{\frac{\Psi(\Delta_B)}N}\right\}
\right].
}
\tag{8}
\]

The estimate compares actual physical and covariant source matrix elements. It neither suppresses the frame by fiat nor approximates the ordered frame by an exponential of a current integral.

For example, for the physical covariance alone the same reasoning and (4) bound its change under the time rotation by the last two terms of (8). The static first term is specifically the change of source needed to pass to the covariant group.

## Cubic and Euler time window

Take $t=TN^{3/2}$ and $s=SN$, with $T,S$ in fixed compact intervals, and write

\[
L_N=|\lambda_N|/\sqrt N.
\]

At small angle $|\theta|\leq C/(\sqrt N L_N)$, equations (7) imply

\[
|\Delta_A|\leq C\sqrt N(L_N^{-1}+L_N^{-2}),
\qquad
|\Delta_B|\leq C(N/L_N+L_N^{-2}).
\tag{9}
\]

The leading upper bound in (8) is therefore

\[
C_{f,g,T_0,S_0}\left[
L_N^{-1}
+\left(\frac{\sqrt{\log(e+N)}}{L_N}\right)^{1/2}
+N^{-1/2}\log(e+N)^{1/4}
\right],
\tag{10}
\]

after enlarging the constant and absorbing the smaller $\Delta_A$ term. Hence (1) proves

\[
\boxed{
\sup_{|T|\leq T_0,\,|S|\leq S_0}
|C_{N,\lambda_N}^{f,g,\mathrm{cov}}(TN^{3/2},SN)
-C_N^{f,g}(TN^{3/2},SN)|\longrightarrow0.
}
\tag{11}
\]

At the proposed spin scale $N=\delta^{-2}$, condition (1) says that the real spectral label may be $\lambda=\Lambda_\delta/\delta$ with $\Lambda_\delta/\sqrt{\log(1/\delta)}\to\infty$. This is considerably closer to the giant scale than the sufficient point-frame condition $|\lambda|\gg N^{3/4}\log(N)^{1/4}$ at time $N^{3/2}$. It still does not cover a fixed rescaled label.

## Positive filtered-resolvent transfer

Let

\[
Q_\eta=\eta(\eta-B)^{-1},
\qquad
Q_{\eta,\lambda}^{\mathrm{cov}}
=\eta(\eta-\mathsf B_\lambda)^{-1}.
\]

For $z_N=z_0N^{-3/2}$ with fixed $z_0>0$ and any $\eta_N$ satisfying $\eta_NN\geq\eta_0>0$, equation (11) gives

\[
\boxed{
\begin{aligned}
&z_N\langle Q_{\eta_N}F_N(f),
(z_N-A)^{-1}Q_{\eta_N}F_N(g)\rangle\\
&\quad-z_N\langle Q_{\eta_N,\lambda_N}^{\mathrm{cov}}F_N(f),
(z_N-\mathsf A_{\lambda_N})^{-1}
Q_{\eta_N,\lambda_N}^{\mathrm{cov}}F_N(g)\rangle
\longrightarrow0.
\end{aligned}}
\tag{12}
\]

To prove it, express the two $B$ filters and the $A$ resolvent by their exponentially weighted time integrals. Commutation turns each integrand into the corresponding joint covariance at $A$ time of order $N^{3/2}$ and $B$ time equal to the difference of the two filter times. On bounded rescaled integration intervals that difference is at most a fixed multiple of $N$, because $\eta_NN\geq\eta_0$. Equation (11) applies uniformly there. The covariance norm bound handles the exponential tails independently of $N$ and the label. Dominated convergence proves (12), including its real positive version when $f=g$.

The same proof gives an unfiltered normalized $A$ resolvent comparison. The admissible chiral widths from the existing source-preservation theorem satisfy $\eta_N\gg\sqrt{\log N}/N$, so they lie within the range of (12).

This transfers the filtered physical source and its actual resolvent matrix element. It does not bound the covariant derivative energy at the cubic frequency. For instance the positive angular derivative estimate has localization cost proportional to $\eta_N\sqrt{\log N}/(N\epsilon)$, and (11) does not remove that cost. A sharp covariant complementary response or a singular-current remainder bound is still needed to determine the profile.
