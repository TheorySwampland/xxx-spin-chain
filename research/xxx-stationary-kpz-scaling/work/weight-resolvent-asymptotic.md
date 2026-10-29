# Exact third-weight resolvent and its leakage

Date: 2026-10-29. Status: analytical derivation with finite exact Pauli algebra, not independently reviewed. No numerical simulation is used. This note analyzes the hierarchy in [the thermal-resolvent note](thermal-resolvent.md) at finite momentum and on the requested joint scale. The original KPZ conjecture remains unresolved.

## Result

The hierarchy through Pauli weight three can be solved exactly. Its zero-frequency atom carries nearly all the density weight as momentum tends to zero. The corresponding dressed zero mode is explicit, but its leakage into weight four is of order \(|k|\) in squared norm, rather than the \(|k|^3\) that would suggest a \(|k|^{3/2}\) frequency scale.

This calculation also supplies an improved explicit lower bound for the full microscopic density resolvent. The lower and upper bounds still leave the KPZ profile undetermined, but they identify the precise operator channel that the next dressing must cancel: spin-current acceleration coupled to a distant spin.

For \(k\in[-\pi,\pi]\), define

\[
s=|\sin(k/2)|,\qquad c=\cos(k/2),\qquad d=2s^2=1-\cos k,
\]

\[
\Delta(k,z)=\sqrt{z^4+4z^2+4s^2},\qquad
E(k,z)=z^2+\frac12+s^2-
\frac{c^2}{2[1+z^2+\Delta(k,z)]}.
\]

The exact weight-three truncation gives the full-resolvent upper bound

\[
\boxed{R(k,z)\leq R^{[3]}(k,z)
=\frac{E(k,z)}{z[E(k,z)+d]}.}
\]

Put \(P(s)=2+3s+4s^2\), and define

\[
h(s)=\frac{4s(1+2s)}{P(s)},\qquad
\ell(s)=\frac{s(4+9s+34s^2+46s^3+64s^4+32s^5)}{P(s)^2}.
\]

An explicit variational lower bound, stronger than the weight-two bound, is

\[
\boxed{
\frac{z}{z^2+d-d^2/[d+\ell(s)+z^2h(s)]}
\leq R(k,z)\leq
\frac{E(k,z)}{z[E(k,z)+d]}.
}
\]

At \(k=0\) both expressions are interpreted continuously as \(1/z\). All quantities are infinite-volume quantities or limits of finite-support operator identities; no interchange with the long-time limit is used.

## Pair-separation basis

In the total-spin-one sector of Pauli weight two, the cross product is the unique spin-one tensor on a pair of sites. Use the centered Fourier basis

\[
Q_f(k)=\sqrt{\frac8L}\sum_x\sum_{r\geq1}
f_r e^{-ik(x+r/2)}(\mathbf S_x\times\mathbf S_{x+r})^z.
\]

Initially take \(f\) of finite support and the ring large enough to avoid wraparound. Product-trace orthogonality gives \(\|Q_f(k)\|_2^2=\sum_r|f_r|^2\). The density vector is

\[
A_k=\frac2{\sqrt L}\sum_xe^{-ikx}S_x^z,
\qquad \|A_k\|_2=1.
\]

Let \(B_1=P_2\mathcal LP_1\) and \(B_2=P_3\mathcal LP_2\), where \(\mathcal L=[H,\cdot]\). With the displayed phase convention,

\[
B_1A_k=b_k e_1,\qquad b_k=-\sqrt2\sin(k/2),\qquad |b_k|^2=d.
\]

The index \(r\) of \(e_r\) is pair separation. The weight-three return operator

\[
M_k=B_2^\dagger B_2
\]

is an explicit half-line Jacobi matrix in this basis.

## Exact separation quadratic form

For ordered triples \(i<j<l\), use the vector tensors

\[
\mathcal A_{ijl}=[(\mathbf S_i\times\mathbf S_j)\times\mathbf S_l]^z,
\qquad
\mathcal B_{ijl}=[\mathbf S_i\times(\mathbf S_j\times\mathbf S_l)]^z.
\]

Their tracial norms and overlap are \(1/16,1/16,1/32\), respectively, as derived in [the transport note](transport-bound.md). Set \(\theta=k/2\), and for each separation define

\[
a_r=e^{-i\theta}f_r-f_{r+1},\qquad
b_r=e^{i\theta}f_r-f_{r+1}.
\]

For a three-site consecutive support the coefficient is \(a_1\mathcal A-b_1\mathcal B\). For larger spans, the left-adjacent and right-adjacent triples have distinct support and are orthogonal. It follows that

\[
\begin{aligned}
\langle f,M_kf\rangle
={}&\frac12\big(|a_1|^2+|b_1|^2-\operatorname{Re}(a_1^*b_1)\big)\\
&+\frac12\sum_{r\geq2}(|a_r|^2+|b_r|^2)\\
={}&\left(\frac12+s^2\right)|f_1|^2
+\frac12|f_2|^2-c\operatorname{Re}(f_1^*f_2)\\
&+\sum_{r\geq2}
\left(|f_r|^2+|f_{r+1}|^2-2c\operatorname{Re}(f_r^*f_{r+1})\right).
\end{aligned}
\]

Thus

\[
(M_k)_{11}=\frac12+s^2,\quad
(M_k)_{22}=\frac32,\quad
(M_k)_{rr}=2\ (r\geq3),
\]

\[
(M_k)_{12}=(M_k)_{21}=-\frac c2,\qquad
(M_k)_{r,r+1}=(M_k)_{r+1,r}=-c\quad(r\geq2).
\]

The useful positive decomposition is

\[
\boxed{
\langle f,M_kf\rangle
=\frac12|f_2-cf_1|^2+\frac32s^2|f_1|^2
+\sum_{r\geq2}\left(|f_{r+1}-cf_r|^2+s^2|f_r|^2\right).
}
\]

In particular, \(M_k\geq s^2I\). The terms mapping weight two back to weight one have already been separated into \(B_1\); they must not be included again in \(M_k\).

## Solving the half-line return

The scalar Green function of \(z^2+M_k\) at separation one is the reciprocal of its minimum quadratic form with \(f_1=1\):

\[
\langle e_1,(z^2+M_k)^{-1}e_1\rangle=\frac1{E(k,z)}.
\]

For \(0<c\leq1\), define the decaying root

\[
\rho=\frac{z^2+2-\Delta(k,z)}{2c},\qquad
c(\rho+\rho^{-1})=z^2+2.
\]

The minimizing sequence is

\[
f_1=1,\qquad
f_r=\frac{c}{1+z^2+\Delta(k,z)}\rho^{r-2}\quad(r\geq2).
\]

The boundary Euler equation is

\[
(z^2+\tfrac32)f_2-cf_3-\frac c2=0.
\]

Evaluating the energy at the first site gives

\[
E(k,z)=z^2+\frac12+s^2-\frac c2f_2,
\]

which is the formula stated above. The limit \(c=0\) is obtained directly or continuously. At \(k=0\), this recovers the exact optimized denominator in the transport note.

The weight-three truncation has tail return \(z(z^2+M_k)^{-1}\). Its initial Schur complement is therefore

\[
R^{[3]}(k,z)=
\left[z+dz\langle e_1,(z^2+M_k)^{-1}e_1\rangle\right]^{-1}
=\frac{E(k,z)}{z[E(k,z)+d]}.
\]

The upper-bound direction follows from the alternating hierarchy; the weight-two expression \(z/(z^2+d)\) is a lower bound.

## Explicit zero mode

At \(k\ne0\), \(M_k\) is invertible. In the odd-weight space \(\mathcal H_1\oplus\mathcal H_3\), define

\[
v_k=A_k+w_k,\qquad
w_k=-B_2M_k^{-1}b_ke_1.
\]

Then \(\mathcal L^{[3]}v_k=0\), because the weight-two component is \(b_ke_1+B_2^\dagger w_k=0\). Its weight-three norm is

\[
\|w_k\|^2=d\langle e_1,M_k^{-1}e_1\rangle
=\frac d{E(k,0)}=h(s),
\]

where

\[
E(k,0)=\frac{s(2+3s+4s^2)}{2(1+2s)}.
\]

Thus the density spectral measure of the truncation has a zero atom of weight

\[
\boxed{
Z_3(k)=\frac1{1+h(s)}
=\frac{2+3s+4s^2}{2+7s+12s^2}
=1-|k|+O(k^2).
}
\]

There are no nonzero frequencies of magnitude below \(s\): the nonzero squared frequencies are those of \(M_k+d|e_1\rangle\langle e_1|\), which is at least \(s^2I\). Consequently the possible KPZ-scale spectral weight at this truncation is entirely its zero mode.

At zero Laplace parameter, its pair-separation root is

\[
\rho_0=\sqrt{\frac{1-s}{1+s}}=1-s+O(s^2).
\]

The dressing therefore extends over separations of order \(|k|^{-1}\), while its total weight-three norm squared is \(h(s)=2s+O(s^2)\). This small norm alone does not establish a long lifetime under the full generator.

## Exact leakage into weight four

Let

\[
\ell(s)=\|P_4\mathcal Lv_k\|^2.
\]

The weight-two part cancels exactly, so \(\mathcal Lv_k=P_4\mathcal Lw_k\). Write \(g=M_k^{-1}b_ke_1\). Its coefficients obey

\[
g_1=\frac{b_k}{E(k,0)},\qquad
g_r=A\rho_0^{r-2}\quad(r\geq2),\qquad
|A|^2=\frac{8(1-s^2)}{P(s)^2}.
\]

The leakage is the weight-four part of \(\mathcal L^2Q_g(k)\), up to a sign. Exact multiplication uses only \(S^aS^b=\delta_{ab}/4+(i/2)\epsilon_{abc}S^c\). Different four-site supports are orthogonal. After translating the first occupied site to zero, the support of span \(R\geq4\) is one of three types:

| Support | Squared coefficient norm before the normalization factor eight |
| --- | --- |
| \(\{0,1,2,R\}\) | \(\displaystyle |A|^2\rho_0^{2(R-4)}\frac{(1-\rho_0^2)^2(1+\rho_0^4)}{32(1+\rho_0^2)^2}\) |
| \(\{0,R-2,R-1,R\}\) | The same expression |
| \(\{0,1,R-1,R\}\) | \(\displaystyle |A|^2\rho_0^{2(R-4)}\frac{(1-\rho_0^2)^4}{8(1+\rho_0^2)^2}\) |

Multiplying by eight and summing the geometric series gives the full \(R\geq4\) contribution

\[
\ell_{\mathrm{tail}}(s)
=\frac{|A|^2s(1+5s^2)}{2(1+s)}
=\frac{4s(1-s)(1+5s^2)}{P(s)^2}.
\]

The remaining support \(\{0,1,2,3\}\) receives the terms with original pair separations one, two, and three. The same finite Pauli multiplication gives

\[
\ell_{\mathrm{boundary}}(s)
=\frac{s^2(13+14s+66s^2+64s^3+32s^4)}{P(s)^2}.
\]

For a reproducible algebraic specification of this last contraction, put \(t=e^{ik/2}\), translate each resulting Pauli word by its leftmost occupied site \(m\), and attach the phase \(t^{2m-r}\) for its original separation \(r\). Use \(g_1/A=(3-\rho_0^2)/(2\rho_0)\), \(g_2/A=1\), \(g_3/A=\rho_0\). The squared Pauli coefficient sum, before multiplying by \(8|A|^2\), is

\[
\frac{(1-\rho_0^2)^2
(33\rho_0^8+24\rho_0^6+138\rho_0^4-176\rho_0^2+189)}
{256\rho_0^2(1+\rho_0^2)^4}.
\]

Combining tail and boundary terms yields

\[
\boxed{
\ell(s)=\frac{s(4+9s+34s^2+46s^3+64s^4+32s^5)}{P(s)^2}
=s-\frac34s^2+O(s^3).
}
\]

The continuous \(s\to1\) limit handles the apparent \(\rho_0^{-2}\) in the intermediate expression. For the normalized vector \(v_k/\sqrt{1+h(s)}\), the squared leakage is \(\ell(s)/(1+h(s))\), with the same leading \(|k|/2\).

## The leading leakage operator

The dominant term has a simple physical interpretation. Define the local vector

\[
\mathbf u_x=
\mathbf S_{x+2}(\mathbf S_x\cdot\mathbf S_{x+1})
-\mathbf S_x(\mathbf S_{x+1}\cdot\mathbf S_{x+2}).
\]

The total spin current \(\mathbf J=\sum_x\mathbf S_x\times\mathbf S_{x+1}\) satisfies

\[
i[H,\mathbf J]=\sum_x\mathbf u_x,
\qquad \tau(u_x^a u_x^b)=\frac{\delta_{ab}}{16}.
\]

The long-separation weight-three dressing consists of a local current crossed with a distant spin. Applying the generator to the current produces \(\mathbf u_x\times\mathbf S_y\) and \(\mathbf S_x\times\mathbf u_y\), the two three-plus-one support families in the table. Their component norms are \(1/32\), half the \(1/16\) norm of the corresponding current-spin tensor. They retain a single separation difference and hence contribute \(O(s)\) after summing the tail.

Terms obtained by differentiating the distant spin combine into a second separation difference. They give the two-plus-two support family, whose summed contribution is \(O(s^3)\). Thus the tempting \(|k|^3\) scale is present in a subchannel, but is dominated by current acceleration:

\[
\ell(s)\sim\frac12\|w_k\|^2\sim s.
\]

This identifies the next required cancellation explicitly. A further odd-weight dressing must remove the current-acceleration–spin channel before the three-plus-two and higher channels can determine a smaller frequency scale.

## Improved full-resolvent lower bound

Use the trial vector \(u_\gamma=A_k+\gamma w_k\), with real \(\gamma\). Its density overlap is one, and

\[
\|u_\gamma\|^2=1+\gamma^2h(s),\qquad
\|\mathcal Lu_\gamma\|^2=(1-\gamma)^2d+\gamma^2\ell(s).
\]

The two terms in the last expression belong to weights two and four and are orthogonal. Resolvent Cauchy–Schwarz therefore gives

\[
R(k,z)\geq
\frac{z}{z^2+(1-\gamma)^2d+\gamma^2[\ell(s)+z^2h(s)]}.
\]

Optimization is elementary:

\[
\gamma_{\mathrm{opt}}=\frac{d}{d+\ell(s)+z^2h(s)}.
\]

This proves the lower bound in the result section. In particular, at low frequency and small \(s\), \(\gamma_{\mathrm{opt}}\sim2s\). The variational estimate uses only a small fraction of the weight-three zero-mode dressing, since using all of it would replace a weight-two error of order \(s^2\) by a larger weight-four error of order \(s\).

## Joint-scale asymptotic

Let the physical momentum and Laplace parameter be

\[
k=\varepsilon p,\qquad \zeta=\varepsilon^{3/2}z,
\qquad z>0.
\]

Uniformly for small \((k,\zeta)\), put \(r=\sqrt{\zeta^2+s^2}\). The exact upper denominator obeys

\[
E(k,\zeta)=r-\frac12r^2+O(r^3).
\]

For each fixed \(p\), the weight-three upper bound consequently satisfies

\[
\varepsilon^{3/2}R^{[3]}(\varepsilon p,\varepsilon^{3/2}z)
\longrightarrow\frac1z.
\]

For Schwartz \(\psi\), its first correction after momentum averaging is

\[
\int\psi(p)\varepsilon^{3/2}R^{[3]}(\varepsilon p,\varepsilon^{3/2}z)\,dp
=\frac1z\int\psi(p)\,dp
-\frac\varepsilon z\int|p|\psi(p)\,dp+o(\varepsilon).
\]

The estimate \(d/[E(k,\zeta)+d]\leq C|\sin(k/2)|\leq C\varepsilon|p|\) supplies domination for this expansion, including \(p=0\).

The improved lower denominator, for fixed nonzero \(p\), has the small-momentum expansion

\[
\zeta^2+d-\frac{d^2}{d+\ell+\zeta^2h}
=\zeta^2+2s^2-4s^3+O(s^4)
\]

on this joint scale. Its scaled resolvent is \(O(\varepsilon)\) and tends to zero. For comparison, the original weight-two lower average has the explicit leading behavior

\[
\int\psi(p)\varepsilon^{3/2}R^{[2]}(\varepsilon p,\varepsilon^{3/2}z)\,dp
=\sqrt2\,\pi\sqrt\varepsilon\,\psi(0)+o(\sqrt\varepsilon).
\]

Thus the new exact two-sided bounds do not yet squeeze the averaged resolvent to a profile. Their substantive information is the solved separation problem, its almost-entire zero atom, the exact nonzero-frequency gap at this truncation, and the leading operator that destroys the zero mode under the full generator.

The next direct microscopic task is to solve or bound the weight-four return operator in the current-acceleration–spin channel, and then construct the necessary weight-five correction. The explicit leakage formula supplies its source term and scale. Identifying the resulting growing-weight recursion with the stationary KPZ resolvent remains open.
