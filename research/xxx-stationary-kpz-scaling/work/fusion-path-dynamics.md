# Fusion path representation of spin dynamics

Date: 2026-10-29. Status: exact finite-volume representation and static spatial limit, not independently reviewed. No numerical computation was performed.

Sequential SU(2) fusion turns the XXX Hamiltonian into explicit local corner recouplings of a nonnegative height path. Its tracial static path law is a discrete Bessel process in the **spatial index**. The physical spin two-point function, however, evolves in a coherent rank-one tensor channel between pairs of fusion paths, including different total-spin sectors. This distinction identifies the dynamical information absent from the static collective law in [the giant-cell note](giant-static-law.md).

The representation below keeps every quantum amplitude. It does not establish a classical Markov evolution in physical time or identify the KPZ profile.

## Basis and boundary convention

For clarity, use an open chain with \(L\) sites and

\[
H_L=\sum_{i=1}^{L-1}\boldsymbol S_i\cdot\boldsymbol S_{i+1}.
\tag{1}
\]

Local observables are embedded with both boundaries tending to infinity. Finite-range locality gives the same infinite-volume dynamics as the periodic convention in the input. The open chain avoids an artificial nonlocal closing bond in a left-associated fusion tree.

Let \(\boldsymbol J_k=\sum_{i=1}^k\boldsymbol S_i\). The nested Casimirs \(\boldsymbol J_k^2\) commute. A fusion basis is

\[
|p;S,M\rangle
=|j_1,\ldots,j_{L-1},j_L=S;M\rangle,
\]

\[
j_0=0,\qquad j_k-j_{k-1}=\pm\frac12,\qquad j_k\geq0,
\qquad -S\leq M\leq S.
\tag{2}
\]

Introduce integer heights

\[
a_k=2j_k+1,\qquad a_0=1,\qquad
a_k-a_{k-1}=\pm1,\qquad a_k\geq1.
\tag{3}
\]

For each endpoint \(a_L=2S+1\), the number of paths is the multiplicity \(d_L(S)\) in the SU(2) decomposition. The Hamiltonian has block form

\[
H_L=\bigoplus_S H_S\otimes I_{V_S}.
\tag{4}
\]

Thus the global descendant label \(M\) is a spectator of the Hamiltonian, but local spin operators need not preserve \(S\).

## Exact local recoupling

Let \(P_i\) exchange sites \(i,i+1\), and set

\[
e_i=I-P_i=2\Pi^{(0)}_{i,i+1},
\qquad
\boldsymbol S_i\cdot\boldsymbol S_{i+1}
=\frac14I-\frac12e_i.
\tag{5}
\]

The operator \(e_i\) can act only if \(a_{i-1}=a_{i+1}=a\). The two possible intermediate heights are \(b=a+1\) and \(b=a-1\), with the latter excluded at \(a=1\). In a real phase gauge,

\[
\boxed{
(e_i)_{b'b}
=\frac{\sqrt{bb'}}a,\qquad b,b'\in\{a+1,a-1\}.
}
\tag{6}
\]

All other path labels are unchanged; if \(a_{i-1}\ne a_{i+1}\), the matrix element is zero. In the ordered return basis \((a+1,a-1)\),

\[
e_i=
\begin{pmatrix}
1+a^{-1}&\sqrt{1-a^{-2}}\\
\sqrt{1-a^{-2}}&1-a^{-1}
\end{pmatrix},
\]

\[
h_i=
\begin{pmatrix}
-\tfrac14-\tfrac1{2a}&-\tfrac12\sqrt{1-a^{-2}}\\
-\tfrac12\sqrt{1-a^{-2}}&-\tfrac14+\tfrac1{2a}
\end{pmatrix}.
\tag{7}
\]

For a nonreturn pair of steps, \(h_i=1/4\). At \(a=1\), the single return state has \(e_i=2\) and bond energy \(-3/4\), as required for a singlet.

One derivation of (6) is to recouple the two new spin-\(1/2\) factors to their singlet. For previous spin \(j=(a-1)/2\), the magnitudes of the two singlet overlaps are
\(\sqrt{(a+1)/(2a)}\) and \(\sqrt{(a-1)/(2a)}\).
Twice their outer product gives (6). In the conventional sequential Clebsch–Gordan basis the two overlaps have opposite signs. The diagonal phase

\[
\eta(p)=(-1)^{A(p)},\qquad
A(p)=\sum_{k=1}^{L-1}\frac{k+1-a_k}{2}\in\mathbb Z
\tag{8}
\]

changes sign under every allowed corner flip and gives the positive entries in (6).

This is the \(q\to1\) limit of the standard Temperley–Lieb path representation: [Aharonov, Jones and Landau, Section 3.1, equation (4)](https://arxiv.org/pdf/quant-ph/0511096) use \(\sqrt{\lambda_b\lambda_{b'}}/\lambda_a\), with \(\lambda_a=\sin(\pi a/k)\). At fixed finite path length, \(k\to\infty\) gives (6). No finite-level truncation is retained here.

The matrices satisfy

\[
e_i^2=2e_i,\qquad e_ie_{i\pm1}e_i=e_i,\qquad
[e_i,e_j]=0\quad(|i-j|>1).
\]

In particular,

\[
\boxed{H_S=\frac{L-1}{4}I-\frac12\sum_{i=1}^{L-1}e_i}
\tag{9}
\]

is a completely explicit real symmetric Hamiltonian on the paths ending at \(2S+1\).

## Static path process

At zero field, each path \(p\), after summing its descendant states, has tracial probability

\[
\mathbb P(p)=\frac{a_L}{2^L}.
\tag{10}
\]

This telescopes into a spatial Markov law:

\[
\boxed{
\mathbb P(a_{k+1}=b\mid a_k=a)=\frac{b}{2a},
\qquad b=a\pm1,\ b\geq1.
}
\tag{11}
\]

The transition sums to one, including at the wall \(a=1\). It is the Doob transform of a simple symmetric walk killed at zero by the positive harmonic function \(a\). Its endpoint law is the total-spin radial law in [the static note](giant-static-law.md).

For the product state proportional to \(e^{2\kappa hM}\), the character recursion gives instead

\[
\mathbb P_{\kappa h}(a\to b)
=\frac{\sinh(b\kappa h)}
{2\cosh(\kappa h)\sinh(a\kappa h)}.
\tag{12}
\]

Multiplying these transitions yields
\(\sinh(a_L\kappa h)/[\sinh(\kappa h)(2\cosh(\kappa h))^L]\),
the exact endpoint character weight.

Set \(X=h^2k\), \(r=hj_k=h(a_k-1)/2\). A Taylor expansion of (12) gives the limiting spatial generator

\[
\mathcal A_\kappa
=\frac18\partial_r^2+
\frac{\kappa}{2}\coth(2\kappa r)\,\partial_r.
\tag{13}
\]

At \(\kappa=0\), the continuous extension is

\[
\mathcal A_0
=\frac18\partial_r^2+\frac1{4r}\partial_r,
\]

the three-dimensional Bessel generator with diffusion amplitude \(1/2\), started from its entrance boundary at zero. Indeed, the step variance is \(h^2/4\), and the biased step mean is
\((h/2)\tanh(\kappa h)\coth(a_k\kappa h)\).

This constructs the joint **spatial** radius law beyond a single cell. The index \(k\) counts added sites, not elapsed quantum time. Equations (11)–(13) are not a stochastic description of \(e^{-itH_L}\).

More explicitly, the \(n\)-step spatial transition is the weighted positive-walk count

\[
\mathbb P_{\kappa h}^{(n)}(a,b)
=\frac{\sinh(b\kappa h)}
{\sinh(a\kappa h)[2\cosh(\kappa h)]^n}
\left[
\binom n{(n+b-a)/2}-\binom n{(n+b+a)/2}
\right],
\tag{13a}
\]

with inadmissible binomial entries set to zero. The two terms follow by reflection at zero. The zero-field formula is its continuous \(\kappa\to0\) limit. Thus all finite-dimensional spatial distributions are fixed explicitly, including the boundary entrance obtained from \(a=1\).

## Explicit spin insertion

The local spin observable is not a diagonal height function. This can be seen at the last site without any \(6j\) notation. Fix a common prefix ending at \(j=j_{L-1}\), and let the two final total spins be
\(S_+=j+1/2\) and \(S_-=j-1/2\).
In the conventional real Clebsch–Gordan convention,

\[
S_L^z\big|_{M,\text{prefix}}
=\frac1{2j+1}
\begin{pmatrix}
M&-\sqrt{(j+\tfrac12)^2-M^2}\\
-\sqrt{(j+\tfrac12)^2-M^2}&-M
\end{pmatrix}.
\tag{14}
\]

The two-dimensional block exists when both total spins admit \(M\); otherwise only the allowed entry is retained. The phase (8) depends only on the prefix, so it is the same for these two endpoint states and leaves (14) unchanged.

For example, the off-diagonal term explicitly connects \(S_+\) and \(S_-\). Replacing spin by a function of the endpoint radius would delete this term.

Every other insertion is obtained by exact site permutation. Let

\[
W_x=P_xP_{x+1}\cdots P_{L-1}.
\]

It moves the last site to \(x\), so

\[
S_x^z=W_xS_L^zW_x^\dagger.
\tag{15}
\]

Each \(P_i=I-e_i\) is already specified by (6). Thus (14)–(15) give an explicit algorithmic definition of every local spin matrix element in the same fusion-path gauge, retaining all phases.

## Rank-one channel for the tracial covariance

The distinction between scalar path weights and the spin tensor channel becomes precise by Wigner–Eckart reduction. Use spherical components \(S_x^q\), with \(S_x^0=S_x^z\), and define reduced multiplicity matrices \(R_x^{S'S}\) by

\[
\langle p';S',M'|S_x^q|p;S,M\rangle
=(-1)^{S'-M'}
\begin{pmatrix}
S'&1&S\\
-M'&q&M
\end{pmatrix}
(R_x^{S'S})_{p'p}.
\tag{16}
\]

Only \(|S'-S|\leq1\) occurs, and the \(S=S'=0\) block is absent. For fixed \(q\), \(3j\)-orthogonality gives

\[
\sum_{M,M'}
\begin{pmatrix}
S'&1&S\\-M'&q&M
\end{pmatrix}^{\!2}
=\frac13.
\]

Using (4), the exact finite-volume correlation is

\[
\boxed{
C_L(x,y;t)
=\frac1{3\,2^L}
\sum_{S,S'}
\operatorname{Tr}_{\mathcal M_S}
\left[
(R_y^{S'S})^\dagger
e^{itH_{S'}}R_x^{S'S}e^{-itH_S}
\right].
}
\tag{17}
\]

Here \(\mathcal M_S\) is the path multiplicity space. There is no additional factor \(2S+1\) in this convention; the representation dimensions are already included in the reduced matrices and the \(3j\) contraction.

For an SU(2)-scalar observable the ordinary trace instead contains
\(\sum_S(2S+1)\operatorname{Tr}_{\mathcal M_S}\).
That is the rank-zero endpoint weight underlying the static path law. Equation (17) shows why that weight alone cannot evolve the spin covariance: spin is a rank-one operator, and its time dependence includes pairs \(S'\ne S\).

The reduced Liouvillian acts as \(\mathcal L_{S'S}R=H_{S'}R-RH_S\). Row-wise vectorization turns its evolution into

\[
\mathcal L_{S'S}
=H_{S'}\otimes I-I\otimes H_S^{\mathsf T},
\qquad
R(t)=e^{itH_{S'}}R(0)e^{-itH_S}.
\tag{18}
\]

The Laplace transform of (17) is therefore a sum of exact matrix elements of
\((z-i\mathcal L_{S'S})^{-1}\), with the spin insertions as source vectors. This is a doubled fusion-path representation of the microscopic resolvent, not an approximation to it.

## Where population closure loses coherence

Even within one fixed \(S,M\) sector, path populations do not evolve autonomously. For a density matrix \(\rho\) on \(\mathcal M_S\),

\[
i\dot\rho_{pq}
=\sum_r(H_{pr}\rho_{rq}-\rho_{pr}H_{rq}),
\]

\[
\dot p_p
=2\sum_rH_{pr}\operatorname{Im}\rho_{rp},
\qquad p_p=\rho_{pp}.
\tag{19}
\]

Thus currents between corner configurations are carried by off-diagonal path coherences. For initially diagonal \(\rho\),

\[
\dot p_p(0)=0,\qquad
\ddot p_p(0)
=2\sum_q|H_{pq}|^2[p_q(0)-p_p(0)].
\tag{20}
\]

A classical corner-flip generator appears only as the second Taylor coefficient, with
\(|H_{pq}|^2=\tfrac14(1-a^{-2})\) on a single return edge. It is not the first-order physical-time generator, and higher orders retain interference between different paths.

There is an exact memory representation of this missing term. Let \(\mathsf P\) project onto diagonal path matrices, \(\mathsf Q=1-\mathsf P\), and \(\mathcal G=-i[H_S,\cdot]\). Since \(\mathsf P\mathcal G\mathsf P=0\), an initially diagonal state satisfies

\[
\frac{d}{dt}\mathsf P\rho(t)
=\int_0^t
\mathsf P\mathcal G\mathsf Q
e^{(t-s)\mathsf Q\mathcal G\mathsf Q}
\mathsf Q\mathcal G\mathsf P\rho(s)\,ds.
\tag{21}
\]

Eliminating coherence therefore produces memory, not automatically positive jump rates. Moreover, the rank-one source in (17) is generally not a population source at all, so a population approximation would require an additional observable projection.

Adding strong dephasing in this basis would produce a different model whose leading eliminated-coherence rates are proportional to \(|H_{pq}|^2\). Such a modification is not present in the fixed closed Hamiltonian. Similarly, a positive imaginary-time path expansion or a ground-state Doob transform does not identify the real-time tracial covariance.

## Large-height limit

Large total-spin radius does not make the local dynamics free. Let the slope variable of the height path be
\(\tau_k^z=(a_k-a_{k-1})/2=\pm1/2\).
At \(a_{i-1}=a\to\infty\), (7) tends to a corner exchange of amplitude \(-1/2\), with diagonal bond energies \(-1/4\) for opposite slopes and \(1/4\) for equal slopes. Thus the limiting local Hamiltonian is

\[
h_{i,\infty}
=\tau_i^z\tau_{i+1}^z
-\tau_i^x\tau_{i+1}^x-\tau_i^y\tau_{i+1}^y.
\tag{22}
\]

A staggered rotation about the \(z\) axis changes the two transverse signs, giving another isotropic XXX interaction. The nonnegative-height constraint and the finite-height corrections remain in the exact path model.

Consequently the large-height local limit preserves the interacting coherent chain rather than turning it into an exclusion-process generator. No uniform long-time estimate permits discarding the height-dependent corrections on the KPZ time scale.

## Concrete continuation target

The representation supplies three compatible ingredients:

* The full spatial path measure (10)–(13), including the collective radius and descendant weight.
* Local quantum corner amplitudes (6)–(9), with no stochastic approximation.
* Explicit rank-one spin sources (14)–(17) for a doubled-path resolvent.

A useful next step would control the low-frequency matrix elements in (18), averaged over the tracial path measure, while retaining the rank-one coherences. If an effective path process emerges, its derivation must explain how the coherence memory (21) contracts in this channel and why the resulting two-point profile is the specified stationary function. Neither the static Bessel law nor the Temperley–Lieb algebra proves that contraction.

The note therefore connects the exact collective static variables to the actual microscopic generator, but leaves the long-time profile identification open.
