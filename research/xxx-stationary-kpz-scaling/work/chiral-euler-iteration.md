# Continuous chiral Euler transport from an iterated radial corrector

Date: 2026-11-01. Status: analytic quantitative corrector and selected-flow Euler theorem, not independently reviewed. No numerical computation was performed.

The selected chiral flow transports long spin packets at speed two. The proof uses the actual centered radial transformations on a shrinking-radius sequence, rather than differentiating a fixed-radius Euler limit. The special coalescing current remains controlled after commuting positive-label averages. Quantitative reconstruction of those finite words supplies the localization needed by the [full-tail contraction estimate](iterated-current-contraction.md). Its quadratic radius recursion admits enough iterations to remove the current's logarithmic susceptibility while keeping every corrector radius subpolynomial in the packet length.

With the unit-clock convention of [the hierarchy construction](twist-hierarchy.md), for every Schwartz profile $f$ and finite $T_0$,

\[
\boxed{
\sup_{|t|\leq T_0}\sup_{s\in\mathbb R}
\left\|G_B(Nt)G_A(s)Z_N(f)
-G_A(s)Z_N(f(\cdot+2t))\right\|_2
\leq C_{f,T_0}[\log(e+N)]^{-1/8}
}
\tag{1}
\]

for all sufficiently large $N$, where $Z_N(f)=\sqrt{3/N}\sum_j f(j/N)n_j^z$. The same statement holds for the full vector packet. The constant need not be uniform over a growing family of profiles. The theorem concerns the specified stationary selected groups; it does not assert uniqueness of arbitrary infinite-chain solutions or identify the Ishimori KPZ profile.

## Exact index current and its spatial Gram

Write $Tn_j=n_{j+1}$ for the index shift and $\mathcal T_r$ for the positive zero-rapidity transformation of radius $r$. Let

\[
\eta=1+\epsilon,\qquad
U_\epsilon=\mathcal T_\eta T^{-1},\qquad
M_j=N_{\eta,0}(T^jW),\qquad 0<\epsilon\leq\tfrac12.
\]

Set $\partial=I-T^{-1}$ and

\[
H_\epsilon=\frac{\eta M_0-n_0}{\epsilon},\qquad
h_\epsilon=\frac{\eta(M_0-\eta n_0)}\epsilon,
\qquad \nu_\epsilon=\eta+1.
\]

The exact exchange identity is

\[
\boxed{
U_\epsilon n_0-n_0=\epsilon\partial H_\epsilon,
\qquad H_\epsilon=\nu_\epsilon n_0+h_\epsilon.
}
\tag{2}
\]

The vector source $h_\epsilon$ is future measurable in the iid chain. The carrier recursion gives

\[
\mathbb E[M_j\mid M_{j+1}]=a_\eta M_{j+1},\qquad
b_\eta:=\mathbb E[n_j\cdot M_j]=\eta(1-a_\eta),
\]

\[
\boxed{
a_\eta=\frac{\eta^2-1}{2\eta^2}
+\frac{(\eta^2-1)^2}{8\eta^3}
\log\frac{(\eta+1)^2}{(\eta-1)^2}.
}
\tag{3}
\]

For example, $1-a_\eta=\int_{-1}^1(1-x^2)/(1+\eta^2+2\eta x)\,dx$. The second identity follows either by direct integration or by taking the squared norm in the one-site vector exchange. Fresh-spin conditioning then gives

\[
\mathbb E[M_j\cdot M_l]=a_\eta^{|j-l|},\qquad
\mathbb E[n_j\cdot M_l]
=b_\eta a_\eta^{j-l}\mathbf1_{\{l\leq j\}}.
\tag{4}
\]

Consequently the full vector covariance of $h=h_\epsilon$ is

\[
\begin{aligned}
\mathbb E|h|^2
&=\frac{\eta^2}{\epsilon^2}(1+\eta^2-2\eta b_\eta),\\
\mathbb E[h\cdot T^rh]
&=\frac{\eta^2}{\epsilon^2}(1-\eta b_\eta)a_\eta^{|r|},
\qquad r\ne0.
\end{aligned}
\tag{5}
\]

Its conserved-spin contact vanishes exactly:

\[
\sum_j\mathbb E[h\cdot n_j]
=\frac\eta\epsilon\left(\frac{b_\eta}{1-a_\eta}-\eta\right)=0.
\tag{6}
\]

Use the vector susceptibility $\chi(F)=\sum_j\mathbb E[F\cdot T^jF]$ and spatial spectral density $K_F(k)$. Equations (3)–(5) imply

\[
\boxed{
\chi(h_\epsilon)
=\frac{\eta^2}{\epsilon^2}
\left(\frac{1+a_\eta}{1-a_\eta}-\eta^2\right)
=2\log(2/\epsilon)+O(1),
\qquad
\sup_kK_{h_\epsilon}(k)\leq C\log(e/\epsilon).
}
\tag{7}
\]

For the uniform bound, $a_\eta=O(\epsilon)$, $1-\eta b_\eta=O(\epsilon)$ and $\mathbb E|h_\epsilon|^2=O(\log(e/\epsilon))$ on the stated displacement interval. The geometric sum of the off-diagonal absolute covariances in (5) is therefore bounded by an absolute constant. These are index-space norms. They are not identified with the Gaussian physical-coordinate susceptibility in [the radial Gram note](radial-current-gram.md).

## Reconstruction of every growing corrector word

Let

\[
\mathcal M_R=(I+\mathcal T_R)/2,
\qquad P_k=\mathcal M_{R_{k-1}}\cdots\mathcal M_{R_0},
\qquad h_k=P_kh_\epsilon,
\]

where $R_0\geq4$ and $R_i\geq2R_{i-1}$. Put $r_k=\max(2,R_0,\ldots,R_{k-1})$. There are absolute $C,c>0$ such that

\[
\boxed{
\left\|h_k-\mathbb E[h_k\mid n_0,\ldots,n_{L-1}]\right\|_2
\leq A_k e^{-cL/r_k^2},
\qquad
A_k=\frac{C^{k+1}(k+2)}\epsilon.
}
\tag{8}
\]

Here is the finite-word justification of the constants. Expand $P_k$ as a convex average over subsets of the $k$ labels, and order each word by increasing radius. The same-input companion formula transforms a lower carrier $N_a$ under a new radius $S\geq2a$ by

\[
\mathcal T_SN_a
=O_{aN_a-SN_S}N_a,
\qquad O_v=2vv^{\mathsf T}/|v|^2-I.
\]

As a function of the two unit directions and $a/S\leq1/2$, this map has uniformly bounded first derivatives. If the sum of the Lipschitz constants of a function of the old carrier directions is $D$, substituting these companion maps increases it by at most a fixed factor: derivatives in the new direction add the sum of the old derivatives, while derivatives in each old direction are bounded separately. Starting from $h_\epsilon$, whose Lipschitz constant is $C/\epsilon$, every word is therefore a function of the original carriers at labels $1,\eta,R_0,\ldots,R_{k-1}$ with total Lipschitz constant at most $C^{k+1}/\epsilon$. No coincident-label companion is used.

The [sequential reconstruction theorem](sequential-carrier-reconstruction.md) approximates each retained carrier using $L$ unit-radius spins. For a radius $a\leq r_k$, its $L^2$ error is bounded by $2e^{-cL/r_k^2}$, after a fixed change of the absolute constant. Indeed its contraction factor is $u/\sinh u$, with $u=\log[(a+1)/|a-1|]$, and $1-u/\sinh u\geq c/r_k^2$. The base carrier is exact. Combining the finitely many approximations and using optimality of conditional expectation proves (8), also after the convex average.

Each $h_k$ is future measurable and rotation covariant. It has zero total-spin contact. The latter follows from (6), since $\mathcal T_Rn-n$ is an index gradient and hence is null in susceptibility. Exponential reconstruction justifies the required covariance sums and the unitary extension of every fixed $\mathcal T_R$ to these susceptibility vectors.

There is also a uniform spectral bound, independent of the word length:

\[
\boxed{K_{h_k}(k')\leq K_{h_\epsilon}(k')\leq C\log(e/\epsilon).}
\tag{9}
\]

Every $\mathcal M_R$ is a contraction commuting with index translations. It therefore contracts each spatial spectral fiber. The covariance densities here are continuous by (8), so the almost-everywhere fiber inequality also holds at zero momentum.

## Local approximation with the conserved contact removed

Put $H=\log(e/\epsilon)$ and let $F_L=\mathbb E[h_k\mid n_0,\ldots,n_{L-1}]$. Define

\[
c_L=\mathbb E\left[F_L\cdot\sum_{j<L}n_j\right],
\qquad F_L^0=F_L-c_Ln_0.
\]

The source $F_L^0$ has exactly zero total-spin contact. Future measurability, the zero contact of $h_k$, and (8) give

\[
|c_L|\leq C A_k r_k^2e^{-cL/r_k^2}.
\tag{10}
\]

To control all spatial momenta, decompose $h_k-F_L$ into differences of its conditional expectations on blocks of lengths $L,2L,4L,\ldots$. A centered function on $d$ consecutive iid sites has spatial-fiber norm at most $C\sqrt d$ times its ordinary $L^2$ norm. Summing the dyadic pieces, exactly as in [the full-tail note](iterated-current-contraction.md), yields

\[
\boxed{
\sup_{k'}\sqrt{K_{h_k-F_L^0}(k')}
\leq \zeta_{k,L}
:=C A_k(\sqrt L+r_k^2)e^{-c'L/r_k^2}.
}
\tag{11}
\]

In particular $\|h_k-F_L^0\|_2\leq\zeta_{k,L}$ and $\sup_{k'}\sqrt{K_{F_L^0}(k')}\leq C\sqrt H+\zeta_{k,L}$. Equation (11) is stronger than a single-cut approximation. It supplies both the susceptibility comparison and the uniform packet-tail bound.

## An explicit growing contraction

The full-tail estimate applies to this exact local approximation. For $S\geq\max(L,2r_k)$, with $A=1+\sum_{i<k}R_i$, it gives

\[
\begin{aligned}
\left|\chi(h_k,\mathcal T_Sh_k)+\tfrac13\chi(h_k)\right|
\leq C\bigg[&\sqrt{LH}\,\zeta_{k,L}
+\frac{A\sqrt L\,H}{S}
+\frac{LH^{3/2}}S\\
&+\frac{L^{3/2}H}{S^2}
+\sqrt H\,\zeta_{k,L}+\zeta_{k,L}^2\bigg].
\end{aligned}
\tag{12}
\]

The essential inputs are special to the transported current. Commutation preserves its relative common-rotation estimate with cost $A/S$. Its moment of order $2+H^{-1}$ is $O(\sqrt H)$. Reverse martingale differences of the radius-$S$ carrier give $\|M_0-M_L\|_q\leq C\sqrt{qL}/S+CL/S^2$, which permits Hölder with $q=O(H)$. Grouping the overlapping translates before Cauchy–Schwarz uses (9) and costs $\sqrt{LH}$. Finally the block-spin detector estimate and the exact geometric remote tail give the same order $LH^{3/2}/S$. The proof and the complete remote source/detector sum are in [iterated-current-contraction.md](iterated-current-contraction.md); neither the remote tail nor the temporal frame is replaced by an independence assumption.

Choose a sufficiently large fixed $C_0$ and recursively set

\[
r_0=2,\qquad
L_i=\lceil C_0r_i^2H\rceil,
\qquad R_i=H^8L_i,
\qquad r_{i+1}=R_i,
\]

\[
\boxed{k_\epsilon=\left\lceil\frac54\log_3 H\right\rceil.}
\tag{13}
\]

Only sufficiently small $\epsilon$ is needed. These radii have the separation used in (8). If

\[
\alpha=\frac54\frac{\log2}{\log3}<1,
\]

then the recursion gives

\[
\boxed{
\log r_{k_\epsilon}=O(H^\alpha\log H)=o(H),
\qquad r_{k_\epsilon}=\epsilon^{-o(1)}.
}
\tag{14}
\]

Indeed $\log r_{i+1}\leq2\log r_i+C\log H$, and $2^{k_\epsilon}=O(H^\alpha)$. The same bound applies uniformly to all earlier radii. Since $\log A_i=H+O(i)$, increasing $C_0$ in (13) makes $\zeta_{i,L_i}\leq e^{-20H}$ for every $i\leq k_\epsilon$, for all sufficiently large $H$. Also $A\leq1+i r_i\leq\sqrt{L_i}$, since $i=O(\log H)$.

Substituting $S=R_i=H^8L_i$ in (12) therefore bounds its right side by $CH^{-6}$. Polarization of $\mathcal M_S=(I+\mathcal T_S)/2$ gives

\[
\chi(h_{i+1})\leq\tfrac13\chi(h_i)+CH^{-6}.
\]

Starting from (7) and iterating exactly $k_\epsilon$ times proves

\[
\boxed{\chi(h_{k_\epsilon})\leq C H^{-1/4}.}
\tag{15}
\]

The power $5/4$ in the iteration count is chosen so that both (14) and (15) hold. A fixed contraction factor below one-half would also suffice with a suitable count. No uniform contraction theorem for arbitrary observables is used.

## The small residual is an actual packet estimate

For a centered source $F$ supported on $L$ sites, the occupied-subset decomposition of the iid product space gives the finite-packet inequality

\[
\left\|\frac1{\sqrt N}\sum_jf(j/N)T^jF\right\|_2
\leq \sqrt{\chi(F)}
\left(\frac1N\sum_j|f(j/N)|^2\right)^{1/2}
+\frac{C_fL^{3/2}}N\|F\|_2.
\tag{16}
\]

Its proof is recorded in the full-tail note; it controls the difference of the square roots of the spectral densities by $C|k|L^{3/2}\|F\|_2$. Thus it remains valid when the susceptibility is small or zero.

Take any fixed $\beta>0$ and $\epsilon_N=N^{-\beta}$. Equations (13)–(14) give $r_{k_{\epsilon_N}}=N^{o(1)}$. Apply (11) and (16) at one final localization length $L=\lceil C_0r_{k_{\epsilon_N}}^2H\rceil=N^{o(1)}$. Together with (15) they prove

\[
\boxed{
\left\|\frac1{\sqrt N}\sum_jf(j/N)T^jh_{k_{\epsilon_N}}\right\|_2
\leq C_fH^{-1/8}+N^{-1+o(1)}.
}
\tag{17}
\]

The bound is uniform for profiles in a fixed bounded Schwartz set. In particular it applies to the finite-difference profiles $N[f(\cdot)-f(\cdot+N^{-1})]$. This proves the finite-momentum control rather than substituting zero-momentum susceptibility for a growing packet.

## Exact corrector at nonzero momentum

For an auxiliary radius $R$, define the index current

\[
b_R=R\,T N_{R,0},\qquad
\mathcal T_Rn_0-n_0=\partial b_R.
\tag{18}
\]

Commutation and the two continuity equations give an exact rectangle identity for $H_\epsilon$. Its possible index-constant remainder is zero by iid shift ergodicity and centering. After the spin subtraction in (2), the identity is

\[
\boxed{
(I-\mathcal T_R)h_\epsilon
=\epsilon^{-1}(S_\epsilon-U_\epsilon)b_R,
\qquad S_\epsilon=I+\epsilon\nu_\epsilon\partial.
}
\tag{19}
\]

This holds for the actual bounded finite-displacement sources in ordinary $L^2$, not just in susceptibility. In particular it keeps the spin-subtraction term at nonzero momentum.

Let

\[
C_k=\tfrac12\sum_{i<k}P_i b_{R_i},
\qquad \widetilde n=n_0+\partial C_k.
\]

Telescoping (19) and using (2) gives

\[
\boxed{
h_\epsilon-h_k=\epsilon^{-1}(S_\epsilon-U_\epsilon)C_k,
\qquad
U_\epsilon\widetilde n
=S_\epsilon\widetilde n+\epsilon\partial h_k.
}
\tag{20}
\]

The displacement cancels from the density correction. The radius-$R$ carrier has spatial covariance $a_R^{|j|}$, with $1-a_R\asymp R^{-2}$ for $R\geq4$. Hence

\[
\sup_kK_{b_R}(k)\leq CR^4,
\qquad
\left\|\frac1{\sqrt N}\sum_jf(j/N)T^j\partial^r C_k\right\|_2
\leq\frac{C_f}{N^r}\sum_{i<k}R_i^2,
\quad r=0,1,2,3.
\tag{21}
\]

For $r=0$ the factor $N^{-r}$ is one. Each $P_i$ commutes with translations and contracts every fiber, so the triangle inequality and discrete profile differences prove (21). With the radii (13) and $\epsilon_N=N^{-\beta}$,

\[
\frac1N\sum_{i<k_{\epsilon_N}}R_i^2=N^{-1+o(1)}.
\tag{22}
\]

## A unitary comparison phase and the discrete Euler estimate

Let $J=\operatorname{Arg}T$, with spectrum in $[-\pi,\pi]$, and put $V_\epsilon=e^{i\epsilon\nu_\epsilon J}$. Both $U_\epsilon$ and $V_\epsilon$ are unitaries and commute. On the entire spatial momentum circle,

\[
\left|1+\epsilon\nu_\epsilon(1-e^{-ik})
-e^{i\epsilon\nu_\epsilon k}\right|
\leq C\epsilon|1-e^{-ik}|^2.
\tag{23}
\]

Use $V_\epsilon$, rather than powers of the nonunitary $S_\epsilon$, to telescope (20). Equations (21) and (23) bound its phase error on a normalized corrected packet by

\[
C_f\epsilon\left[N^{-2}+N^{-3}\sum_iR_i^2\right].
\]

The residual term is $\epsilon\partial h_k$. By (17), its packet norm is at most $C_f\epsilon N^{-1}[H^{-1/8}+N^{-1+o(1)}]$. Telescope over $|m|\leq NT_0/\epsilon+1$, using the unitarity of both comparison groups, and then remove the endpoint correctors using (21)–(22). This proves

\[
\boxed{
\sup_{|t|\leq T_0}
\left\|U_{\epsilon_N}^{\lfloor Nt/\epsilon_N\rfloor}Z_N(f)
-Z_N(f(\cdot-\nu_{\epsilon_N}t))\right\|_2
\leq C_{f,T_0}H^{-1/8}+N^{-1+o(1)}.
}
\tag{24}
\]

For completeness the comparison phase gives the displayed profile translation with an $O_f(N^{-1})$ error. If $a=\epsilon\nu_\epsilon m$, choose an integer $l$ with $|a-l|\leq1$. The norm of $JZ_N(f)$ is $O_f(N^{-1})$, so $e^{iaJ}Z_N(f)$ differs from $T^lZ_N(f)$ by that amount. The latter is exactly $Z_N(f(\cdot-l/N))$. Profile translation then replaces $l/N$ by $\nu_\epsilon t$, including the step rounding. The argument is uniform over negative $m$ as well, since the two telescoped groups are unitaries.

Equation (24) is the required discrete Euler estimate on an explicit shrinking-radius sequence. It holds for every fixed $\beta>0$, with the large-$N$ threshold allowed to depend on $\beta$.

## Passage to the selected continuous group

The [radial-step approximation](radial-step-discretization.md) proves

\[
\sup_{|t|\leq T_0}
\|G_B(-Nt)Z_N(f)-U_\epsilon^{\lfloor Nt/\epsilon\rfloor}Z_N(f)\|_2
\leq C_{f,T_0}
\left[\sqrt N\epsilon\log(e/\epsilon)
+\sqrt\epsilon+\epsilon/\sqrt N\right]^{1/3}.
\tag{25}
\]

Choose $\epsilon_N=N^{-1}$. This is the same sequence used in (24), and the right side of (25) is $O(N^{-1/6}\log(e+N)^{1/3})$. Also $\nu_{\epsilon_N}=2+N^{-1}$. Combining (24)–(25), then replacing $t$ by $-t$, proves (1) at $s=0$. Every operator in that comparison commutes with $G_A(s)$ and index translations. Applying the common $G_A(s)$ preserves its norm exactly, which gives the unrestricted supremum over $s$ in (1).

The two approximation limits are therefore taken on one proved diagonal. The argument does not identify the auxiliary positive-label map with its infinitesimal flow at a fixed radius, and it does not discard the temporal rotation appearing in the critical spatial-twist identity. It establishes the continuous chiral Euler translation needed in that identity; the remaining physical Ishimori dynamics and temporal-frame coupling are separate questions.
