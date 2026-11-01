# A two-seam counting source for the anchored current profile

Date: 2026-11-01. Status: exact source representation, uniform curvature estimate and controlled finite cutoff, not independently reviewed. No numerical computation was performed.

The anchored-current criterion can be expressed through a bounded unitary source that changes only two bonds of the Hamiltonian. Its finite-volume realization is an integrable gauge twist, and its regular-point transfer representation uses powers of a twisted translation rather than an isolated triplet insertion. At the required spatial scale, the variance can be extracted from small real counting fields with a time-uniform error. This avoids differentiating individual singular thermal form factors.

The result is a controlled source representation, not an evaluated long-time asymptotic. The two seams retain their common quantum history. A finite coherent rational-$R$ network approximates both the source and its normalized curvature with explicit spatial and Trotter errors.

## Exact echo and its two local seams

Use the Pauli density and physical current conventions of [the anchored criterion](anchored-current-profile.md):

\[
q_x=\sigma_x^z,\qquad J_x=2j_x,
\qquad j_x=(S_x\times S_{x+1})^z,
\qquad Q_n=\sum_{x=1}^nq_x,\quad n\geq1.
\]

Let $D_n(\eta)=e^{i\eta Q_n}$. Define the quasilocal unitary and its tracial expectation by

\[
\mathcal E_n(\eta,t)=\alpha_t(D_n(\eta))D_n(\eta)^*,
\qquad
\chi_n(\eta,t)=\tau(\mathcal E_n(\eta,t)).
\tag{1}
\]

In finite volume this is the relative evolution

\[
\mathcal E_n(\eta,t)=e^{itH}e^{-itH_\eta},
\qquad H_\eta=D_n(\eta)HD_n(\eta)^*.
\tag{2}
\]

The infinite-volume expression means the cocycle in (1), not an exponential of a bounded infinite sum. Put $h_x^\perp=S_x^xS_{x+1}^x+S_x^yS_{x+1}^y$. Since simultaneous axial rotation of both ends leaves a bond unchanged,

\[
\boxed{
H_\eta-H=(\cos2\eta-1)(h_0^\perp+h_n^\perp)
+\sin2\eta\,(j_n-j_0).
}
\tag{3}
\]

The formula follows directly by writing $h^\perp=(S^+S^-+S^-S^+)/2$. In particular,

\[
\partial_\eta H_\eta|_0=J_n-J_0,
\qquad
\|H_\eta-H\|\leq2|\sin\eta|\quad(\eta\in\mathbb R).
\tag{4}
\]

Thus the counting field is a bounded two-bond perturbation, even when the counted interval grows. Its interaction-picture equation is

\[
\partial_t\mathcal E_n(\eta,t)
=-i\alpha_t(H_\eta-H)\mathcal E_n(\eta,t).
\tag{5}
\]

Let $B_n(t)=Q_n-\alpha_t(Q_n)=I_n(t)-I_0(t)$. Differentiation of the complete bounded source gives

\[
\boxed{
\partial_\eta\mathcal E_n(0,t)=-iB_n(t),
\qquad
-\partial_\eta^2\chi_n(0,t)=\tau(B_n(t)^2).
}
\tag{6}
\]

The second identity uses traciality to combine the two mixed products. The mean transferred charge is zero. Spin reversal and traciality make $\chi_n$ real and even in real $\eta$.

The quantum-generating-function representation itself is standard; see, for example, the counting formula in [Valli et al., Supplemental Material, equation (S1)](https://journals.aps.org/prl/supplemental/10.1103/f3c4-n21z/SM.pdf). The additional points below are its exact connection to the specified anchored profile, uniform control of curvature, its two-seam transfer realization, and a cutoff valid on the growing observation scale.

## Positivity and an entire bound in the counting field

Let $P_r$ be the spectral projections of $Q_n$. At the tracial state,

\[
\chi_n(\eta,t)=\sum_{r,s}e^{i\eta(r-s)}p_{rs}(t),
\qquad
p_{rs}(t)=\tau(\alpha_t(P_r)P_s)\geq0.
\tag{7}
\]

Positivity follows by inserting $P_s$ on both sides under the trace. The probabilities sum to one, and both marginals are the binomial law of $Q_n$, independently of time. Hence (7) is a genuine two-measurement counting distribution. This does not turn the intervening quantum evolution into a positive local path process.

For an observation length $L>0$, write

\[
\mathcal Z_{n,L}(z,t)=\chi_n(z/\sqrt L,t),\qquad z\in\mathbb C.
\tag{8}
\]

Tracial Cauchy–Schwarz and time invariance give the exact bound

\[
\begin{aligned}
|\mathcal Z_{n,L}(z,t)|
&\leq\left[
\tau e^{-2\operatorname{Im}z\,\alpha_t(Q_n)/\sqrt L}
\tau e^{2\operatorname{Im}z\,Q_n/\sqrt L}
\right]^{1/2}\\
&=\cosh(2\operatorname{Im}z/\sqrt L)^n
\leq\exp\left[\frac{2n}{L}(\operatorname{Im}z)^2\right].
\end{aligned}
\tag{9}
\]

Thus for $n/L$ in a bounded interval these entire functions are locally bounded uniformly over all times. Subsequence limits are entire, and convergence on a real interval with an accumulation point determines a locally uniform complex limit and its derivatives. No such convergence of the complete counting function is assumed below.

More directly, if $X=(r-s)/\sqrt L$ has law (7), then

\[
\mathbb EX^2=\frac{\tau(B_n(t)^2)}L,
\qquad
\mathbb EX^4
\leq\frac{16\tau(Q_n^4)}{L^2}
=\frac{16(3n^2-2n)}{L^2}
\leq48(n/L)^2.
\tag{10}
\]

Only the two binomial marginals and $(r-s)^4\leq8(r^4+s^4)$ are used. The elementary cosine remainder therefore proves, for every real $\theta\ne0$,

\[
\boxed{
0\leq\frac{\tau(B_n(t)^2)}L
-\frac{2[1-\mathcal Z_{n,L}(\theta,t)]}{\theta^2}
\leq4\theta^2(n/L)^2.
}
\tag{11}
\]

This is a uniform curvature estimate, not a presumed Gaussian or KPZ counting law.

## An equivalent bounded-source target

Take $L(t)=a t^{2/3}$ with one fixed $a>0$, $n=\lfloor L(t)|u|\rfloor$, and let $V_{\rm KPZ}(u)$ be the exact variance profile in [the anchored theorem](anchored-current-profile.md):

\[
V_{\rm KPZ}(u)=2|u|-
\frac{g(\sqrt{v_{\rm PS}}u)-g(0)}{\sqrt{v_{\rm PS}}}.
\tag{12}
\]

Reflection and spin reversal identify positive and negative interval orientations. By (11) and the anchored equivalence, the original conjecture is equivalent to

\[
\boxed{
\lim_{\theta\to0}\limsup_{t\to\infty}
\sup_{|u|\leq R}
\left|
\frac{2[1-\mathcal Z_{\lfloor L(t)|u|\rfloor,L(t)}(\theta,t)]}{\theta^2}
-V_{\rm KPZ}(u)
\right|=0
\quad\text{for every }R<\infty.
}
\tag{13}
\]

Indeed (11) bounds the difference from the actual anchored variance by $4\theta^2(R+L^{-1})^2$. Sending the limits in the stated order proves either implication. At $n=0$ take the source equal to one.

The real microscopic counting field is $\eta=\theta/\sqrt{L(t)}$, of order $t^{-1/3}$. Equation (13) does not request convergence of the full counting distribution or identify it with a KPZ height law. Only the curvature after the long-time limit is tested, with the uniform error supplied by (11).

## Integrable gauge seam and twisted translation

Use the rational regular $R$ matrix

\[
R_{ax}(w)=\frac{wI+iP_{ax}}{w+i},
\qquad R(0)=P,
\qquad T_a(w)=R_{a,m}(w)\cdots R_{a,1}(w),
\tag{14}
\]

on a finite periodic ring of length $m>n$. Let $g(\eta)=e^{i\eta\sigma^z}$, and define the usual row transfer and its global axial twist by

\[
t(w)=\operatorname{tr}_aT_a(w),
\qquad t_g(w)=\operatorname{tr}_a[g_aT_a(w)].
\]

The permutation train gives $t(0)=\mathsf S$, where $\mathsf S$ translates spins one site to the right, and

\[
t_g(0)=g_1\mathsf S.
\]

Consequently the interval counting operator has the exact regular-point representation

\[
\boxed{D_n(\eta)=t_g(0)^n t(0)^{-n}.}
\tag{15}
\]

All factors in (15) are unitary for real $\eta$; no inverse of a collapsed thermal transfer matrix occurs. The standard inverse-problem and twisted-transfer framework is developed in [Kitanine–Maillet–Slavnov–Terras, Sections 2–4](https://arxiv.org/pdf/hep-th/0407108). Formula (15) also follows directly here from the shift identity, without selecting a Bethe state or discarding magnetization sectors.

Since the physical Hamiltonian commutes with translation, (2) becomes

\[
\boxed{
\chi_n(\eta,t)
=\tau\!\left[e^{itH}t_g(0)^n e^{-itH}t_g(0)^{-n}\right].
}
\tag{16}
\]

There is a second useful transfer description. Write $T_a=T_{a,\rm out}T_{a,\rm in}$, where the inner segment is the counted interval. The $U(1)$ invariance $[R_{ax},g_ag_x]=0$ gives

\[
D_nT_{a,\rm in}(w)D_n^*=g_a^*T_{a,\rm in}(w)g_a.
\]

Thus the conjugated commuting transfer family is

\[
\boxed{
t_\eta(w)=D_n t(w)D_n^*
=\operatorname{tr}_a\!\left[
T_{a,\rm out}(w)g_a^*T_{a,\rm in}(w)g_a\right].
}
\tag{17}
\]

The two auxiliary twist matrices are the two seams of opposite sign. Its logarithmic derivative generates $H_\eta$ with the same scalar convention as $H$. Therefore each perturbed Hamiltonian is integrable and isospectral to $H$. The global-twist family $t_g$ in (15) and the zero-net-twist gauge family $t_\eta$ in (17) are different objects and must not be conflated.

In general $H$ and $H_\eta$ do not commute. The equality of their spectra does not evaluate their echo. For example, its finite-ring energy representation retains the complete overlap weights,

\[
\chi_n(\eta,t)=2^{-m}\sum_{r,s}
e^{it(E_r-E_s)}
|\langle r|D_n(\eta)|s\rangle|^2.
\tag{18}
\]

These weights are positive in the Hamiltonian-frequency representation, but computing them still requires the source. An eigenvalue-only treatment loses precisely this information.

## A finite coherent rational network with controlled error

Choose an even periodic box containing $[1,n]$ and a margin $r$ on both sides; its length $m$ is of order $n+2r$. Let $\alpha_t^{(m)}$ be its dynamics, with the wrap bond outside that margin. The cocycle equation (5) and a Lieb–Robinson estimate for the two local seam bonds give, for real $\eta$,

\[
\boxed{
\|\mathcal E_n(\eta,t)-\mathcal E_n^{(m)}(\eta,t)\|
\leq C(1+|t|)\min\{1,|\eta|\}
e^{-\mu(r-v|t|)}.
}
\tag{19}
\]

The norm comparison uses the embedding of the finite box algebra in the infinite chain. One obtains it by Duhamel comparison of the two unitary cocycles and integrating the locality bound for $\alpha_s(H_\eta-H)$. The estimate is independent of interval length except through the required box geometry.

The curvature admits a separate estimate without dividing by the counting field. Exact continuity gives both $B_n$ and its finite-box version as integrals of the difference of the same two local currents. Hence

\[
\|B_n(t)-B_n^{(m)}(t)\|
\leq C(1+|t|)e^{-\mu(r-v|t|)}.
\]

Since each has tracial $L^2$ norm at most $2\sqrt n$,

\[
\boxed{
\left|\frac{\tau(B_n(t)^2)}L
-\frac{\tau_m(B_n^{(m)}(t)^2)}L\right|
\leq C\frac{\sqrt n}{L}(1+|t|)
e^{-\mu(r-v|t|)}.
}
\tag{20}
\]

Now split the finite periodic Hamiltonian into even and odd bond sums and put

\[
U_{M,m}(t)=
\left[e^{-i(t/M)H_{\rm even}}
e^{-i(t/M)H_{\rm odd}}\right]^M.
\]

There are only $O(m)$ noncommuting neighboring pairs of bonds. The unitary Lie-product error therefore gives

\[
\boxed{\|e^{-itH_m}-U_{M,m}(t)\|
\leq C\frac{m t^2}{M}.}
\tag{21}
\]

For $|t|/M\leq1$, every two-site gate is exactly a rational checked-$R$ vertex, up to a scalar phase:

\[
e^{-i\delta h_{x,x+1}}
=e^{-i\delta/4}\check R_{x,x+1}(\tan(\delta/2)),
\qquad
\check R(w)=PR(w)=\frac{I-iwP}{1-iw}.
\tag{22}
\]

The scalar phases cancel in the echo. Thus

\[
\chi_{n;M,m}(\eta,t)
=\tau_m\!\left[
U_{M,m}(t)^*D_n(\eta)U_{M,m}(t)D_n(\eta)^*\right]
\tag{23}
\]

is a completely specified finite coherent $R$ network with the two gauge seams. It retains all intermediate spin sectors and returns to either seam. No stochastic replacement of the gates is made.

Equation (21) bounds the echo error by $2Cm t^2/M$, uniformly in real $\eta$. It also controls the normalized curvature. If $\epsilon=\|e^{-itH_m}-U_{M,m}(t)\|$, then

\[
\|\alpha_t^{(m)}(Q_n)-U_{M,m}(t)^*Q_nU_{M,m}(t)\|_2
\leq2\epsilon\sqrt n,
\]

\[
\boxed{
\left|\frac{\tau_m(B_n^{(m)}(t)^2)}L
+\left.\partial_\theta^2
\chi_{n;M,m}(\theta/\sqrt L,t)\right|_{\theta=0}\right|
\leq8(n/L)\epsilon.
}
\tag{24}
\]

For $n\leq RL(t)$, $L(t)=at^{2/3}$, one concrete choice is $r=v t+2\mu^{-1}\log(e+t)$ and $M=\lceil t^4\rceil$ for large $t$. Then $m=O_R(t)$, the spatial curvature error tends to zero, and the Trotter curvature error is $O_R(t^{-1})$. The network has $O_R(t^5)$ local gates. This is an analytic cutoff statement, not a recommendation to evaluate that large trace numerically.

The entire and fourth-moment bounds (9)–(11) remain valid with any unitary $U_{M,m}$ in place of Hamiltonian time evolution. Consequently curvature extraction and finite-network approximation can be combined without an uncontrolled derivative of the Trotter error.

## Transfer through the thermal regulator

Define the unsymmetrized thermal echo

\[
\chi_{\beta,n}(\eta,t)=\omega_\beta(\mathcal E_n(\eta,t)).
\tag{25}
\]

The Gibbs state generally does not commute with $Q_n$, so (25) is not asserted to be a positive two-measurement counting characteristic function. Positivity in (7), the binomial marginals and the uniform curvature remainder (11) were tracial statements.

Nevertheless the [thermal state-transfer estimate](thermal-state-transfer.md) applies directly to the bounded real-field echo. Localize it to an interval of $O(t+n)$ sites by (19), and use the reduced-density error $q(\beta,\cdot)$ from that note. For $n\leq RL(t)$ and real $\theta$ in a fixed compact set,

\[
\boxed{
\sup_{n\leq RL(t)}
|\chi_{\beta(t),n}(\theta/\sqrt{L(t)},t)
-\chi_n(\theta/\sqrt{L(t)},t)|
\leq q(\beta(t),C_Rt)+o(1)\longrightarrow0
}
\tag{26}
\]

whenever $\beta(t)^2t\to0$. The error is uniform over the stated real fields. One may therefore use the thermal echo in (13), taking the long-time limit at each fixed nonzero $\theta$ before sending $\theta$ to zero. No thermal counting-field positivity is required for this substitution.

There is also direct variance transfer. The observable $B_n(t)^2/L$ has bounded tracial $L^2$ norm for $n/L\leq R$, since

\[
\|B_n(t)/\sqrt L\|_4
\leq2\|Q_n/\sqrt L\|_4
\leq C\sqrt{n/L}.
\]

Locality with a logarithmic buffer and the same density estimate give

\[
\boxed{
\sup_{n\leq RL(t)}
\left|\frac{\omega_{\beta(t)}(B_n(t)^2)-\tau(B_n(t)^2)}{L(t)}\right|
\leq C_R q(\beta(t),C_Rt)+o(1)\longrightarrow0.
}
\tag{27}
\]

At nonzero temperature the real curvature obeys $-\operatorname{Re}\partial_\eta^2\chi_{\beta,n}(0,t)=\omega_\beta(B_n(t)^2)$; cyclic tracial manipulations are not needed for this real-part identity.

## Remaining resummation

The source can now be kept bounded at a real counting field throughout a finite rational network or a thermal transfer calculation. Its curvature is uniformly controlled and is exactly the original profile target through (13). The source has not been replaced by the homogeneous thermofield vacuum, and the two seam amplitudes have not been made independent.

What is still missing is an asymptotic evaluation of this coherent two-seam echo at separation $n\asymp t^{2/3}$ and counting field $\eta\asymp t^{-1/3}$, with sufficient small-field control. Equality of the spectra of $H$ and $H_\eta$, a fixed-excitation form-factor truncation, or a single-bond counting law does not supply that evaluation. The controlled cutoff and thermal window leave a specific finite-source resummation problem; they do not prove the KPZ profile or its failure.
