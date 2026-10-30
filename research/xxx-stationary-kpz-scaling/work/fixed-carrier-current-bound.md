# A quantitative bound for a fixed residual carrier current

Date: 2026-10-29. Status: exact finite-channel argument and quantitative consequence, not independently reviewed. No numerical calculation was performed.

Fix one auxiliary parameter $b>1$, and let

\[
\Theta=\theta_{b-1/2,0},\qquad
\chi_b=\frac{b^2-\frac14}{3},\qquad
D_b=B_b^z-4\chi_bS^z.
\]

The observable $D_b$ is understood first in the zero-momentum susceptibility Hilbert space. Its discrete-time partial sum obeys

\[
\boxed{
\left\|\sum_{r=0}^{m-1}\Theta^rD_b\right\|_0^2
\leq C_b m^{5/3},\qquad m\geq1.
}
\tag{1}
\]

The constant is finite at each fixed $b$; no uniform large-$b$ bound is asserted here. In particular, (1) applies to $b=2$, whose spin drift is the integer $4\chi_2=5$.

The main estimate uses a second, large carrier $c$. For every integer $n\geq2$,

\[
J_{n,c}=\frac1n\sum_{r=0}^{n-1}\theta_c^rD_b,
\qquad \theta_c:=\theta_{c-1/2,0},
\]

\[
\boxed{
\|J_{n,c}\|_0^2
\leq C_b\left[\frac1n+\frac {n^2}{c^4}
+e^{-\gamma_b\sqrt c}\right].
}
\tag{2}
\]

The proof combines contraction of the full finite-interval rank-one channel with an exact Dirichlet bound for its entire remote spatial tail. Time-reversal parity improves the source estimate because the anchored residual has no Pauli word below weight three. This improves the initial $12/7$ residual-variance exponent to $5/3$. The proof does not replace the channel by its one-spin compression.

## An anchored representative without a one-site term

Use a cut at site zero, and put $r_b=1-b^{-2}$. The exact one-site conditional trace of the boundary spin is

\[
\mathbb E_{[1,\infty)}B_{b,0}^z=r_bB_{b,1}^z.
\]

Define

\[
\boxed{
A_b=b^2(B_{b,0}^z-r_bB_{b,1}^z)-4\chi_bS_0^z.
}
\tag{3}
\]

The boundary recursion gives the convergent series

\[
B_{b,0}^z
=\sum_{x\geq0}r_b^x\tau_x(B_{b,0}^z-r_bB_{b,1}^z).
\]

Consequently $A_b=D_b$ in the zero-momentum susceptibility quotient. This equality is not claimed at nonzero momentum.

The operator $A_b$ has zero conditional trace over site zero. Its one-site Pauli component also vanishes: the exact overlap is
$\tau(B_{b,0}^zS_0^z)=\chi_b/b^2$, so the first term in (3) has one-site component $4\chi_bS_0^z$.

Let

\[
A_L=\mathbb E_{[0,L-1]}A_b-\mathbb E_{[0,L-2]}A_b,
\qquad L\geq2.
\tag{4}
\]

Every nonzero Pauli word in $A_L$ occupies both endpoints. Each $A_L$ is a total-spin rank-one operator and is odd under simultaneous physical spin time reversal. Its Pauli words therefore have odd weight; removing the one-site component leaves minimum weight three. In particular $A_2=0$. The fixed-$b$ boundary absorption bound implies

\[
\boxed{
A_b=\sum_{L\geq2}A_L,\qquad
\|A_L\|_{2,\tau}\leq K_b e^{-\nu_b L}.
}
\tag{5}
\]

The series converges in susceptibility norm as well, since
$\|A_L\|_0\leq\sqrt{2L-1}\|A_L\|_{2,\tau}$. All range moments used below are therefore finite. This exact-span expansion avoids a sum of absolute Pauli coefficients.

## Source contraction from survival of the original site

Fix the bath parameter $c$ and an iteration count $r\geq1$. Let $V_r$ be the composite gate containing $r$ independent spin-$(c-1/2)$ auxiliary factors, and define

\[
\mathcal E(X)=\operatorname{tr}_{1/2}
[V_r^\dagger(I\otimes X)V_r],
\qquad
\mathcal T_\alpha(X)=\operatorname{tr}_{1/2}
[V_r^\dagger(\sigma^\alpha\otimes X)V_r].
\]

Put

\[
t_c=1-\frac4{3c^2}+\frac1{3c^4},\qquad
p_r=1-t_c^r
\leq\frac{4r\chi_c}{c^4}\leq\frac{4r}{3c^2}.
\tag{6}
\]

For a physical observable $P$ on an interval $I$, let $\Gamma_I(P)$ be the auxiliary source obtained by conjugating $P$ with the finite composite train and tracing all physical sites in $I$. Its embedding into the remaining physical tail is exactly the conditional expectation of $\theta_c^rP$ beyond $I$.

The [original-site survival identity](moving-current-gauge.md#exact-survival-of-the-original-site) gives, whenever $P$ is rooted at its left endpoint,

\[
\|\Gamma_I(P)\|_2\leq\sqrt{p_r}\|P\|_2.
\tag{7}
\]

Indeed, tracing the original left endpoint removes at most the fraction $p_r$ of its squared norm, and tracing the remaining interval is a further contraction. For an arbitrary traceless $P$ on $\ell$ sites, decompose it into its $\ell$ orthogonal left-anchor components. Applying (7) and Cauchy–Schwarz yields

\[
\boxed{
\|\Gamma_I(P)\|_2^2
\leq\ell p_r\|P\|_2^2.
}
\tag{8}
\]

Reflection gives the same statement for the reversed train, using right-anchor components.

## A finite-range Dirichlet source bound

Let $A$ have exact span $L\geq2$, with both endpoints occupied and no one-site Pauli word. In the train convention used here, the rightmost physical Pauli insertion is the outer transfer. Write

\[
A=\sum_\alpha P_\alpha\otimes\sigma^\alpha_{L-1}.
\]

Each $P_\alpha$ is traceless on the first $L-1$ sites, and
$\sum_\alpha\|P_\alpha\|_2^2=\|A\|_2^2$.
Its source and a one-site lift are

\[
Q_A=\sum_\alpha\mathcal T_\alpha
\bigl(\Gamma_{[0,L-2]}(P_\alpha)\bigr),
\qquad
F_A=\sum_\alpha\sigma^\alpha\otimes
\Gamma_{[0,L-2]}(P_\alpha).
\tag{9}
\]

The physical trace of $F_A$ is zero. Equation (8) gives

\[
\|F_A\|_2^2
\leq(L-1)p_r\|A\|_2^2.
\tag{10}
\]

For $|z|=1$ and every auxiliary matrix $X$,

\[
\langle Q_A,X\rangle
=\langle F_A,V_rXV_r^\dagger-zX\rangle,
\]

\[
\|V_rXV_r^\dagger-zX\|_2^2
=2\operatorname{Re}\langle X,(I-z\mathcal E)X\rangle.
\]

Thus

\[
\boxed{
|\langle Q_A,X\rangle|^2
\leq\kappa_A\operatorname{Re}
\langle X,(I-z\mathcal E)X\rangle,
\quad
\kappa_A=2(L-1)p_r\|A\|_2^2.
}
\tag{11}
\]

The detector for a second exact-span observable $B$ of length $M$ is the corresponding source for the reversed train and reflected physical word. The same proof starts from its left endpoint. Its Dirichlet constant is
$\kappa_B=2(M-1)p_r\|B\|_2^2$.
Using phase $\bar z$ for the reversed channel gives precisely the same real form as in (11), because the reversed channel is the adjoint up to auxiliary-order reversal.

All sources are centered. The fixed-parameter [composite absorption bound](composite-carrier-gap.md) makes $I-z\mathcal E$ invertible on centered matrices. Set $X=(I-z\mathcal E)^{-1}Q_A$. Equation (11) first gives

\[
\operatorname{Re}\langle X,Q_A\rangle\leq\kappa_A.
\]

Applying the detector bound then proves

\[
\boxed{
|\langle Q_B^{\rm det},(I-z\mathcal E)^{-1}Q_A\rangle|
\leq\sqrt{\kappa_A\kappa_B}
=2p_r\sqrt{(L-1)(M-1)}\|A\|_2\|B\|_2.
}
\tag{12}
\]

This is the entire signed spatial Fourier tail once the supports no longer overlap. The starting separation contributes only a unit-modulus phase. The opposite disjoint tail is zero by right-half-chain causality. No absolute spatial sum, Hermitian channel gap, or expansion in individual Pauli words is used.

## The parity gain for the actual residual

The estimate (8) uses only tracelessness. The actual coefficients $P_\alpha$ in (9) are even under spin time reversal: the target $A_L$ is odd and the removed endpoint Pauli factor is odd. They are also traceless, because the opposite endpoint remains occupied.

The [parity source contraction](parity-source-contraction.md) proves the stronger finite-train bound

\[
\boxed{
\|\Gamma_I(P)\|_2^2
\leq C\ell^5\frac{r^2}{c^4}\|P\|_2^2
}
\tag{12a}
\]

for every even, traceless physical operator $P$ on $\ell$ sites. It is valid for all iteration counts $r$ and bath sizes $c$, with no restriction $r\leq c$.

The proof is a finite-dimensional parity argument. The single-gate physical Pauli emission map on auxiliary ranks at most $J$ has norm at most $C(J+1)/c$. In one $\ell$-site train, auxiliary rank never exceeds $2\ell$. This bounds physical parity-flip amplitude by $C\ell^2/c$. The one-row source amplitude from odd input is at most $C\sqrt\ell/c$, while an even traceless input needs a second emission and has amplitude at most $C\ell^2/c^2$.

Repeated fresh carriers define a completely positive map on the covariance matrix of physical operators. Global time-reversal symmetry makes its even and odd blocks independent. The physical identity is absorbing; its coherences with even traceless operators cannot feed populations because only the no-emission Kraus map acts on the identity and that map preserves trace. If $p_{\mathrm o}(r)$ and $p_0(r)$ are the odd and identity populations starting from an even traceless input of unit norm, then

\[
p_{\mathrm o}(r+1)\leq p_{\mathrm o}(r)+C\ell^4/c^2,
\qquad
p_0(r+1)\leq p_0(r)+C\ell p_{\mathrm o}(r)/c^2+C\ell^4/c^4.
\]

Summing gives (12a). The linked note supplies the exact emission formula and full operator-state construction.

Inserting (12a) in the same lift (9) therefore improves its Dirichlet constant to

\[
\kappa_{A_L}\leq C L^5\frac{r^2}{c^4}\|A_L\|_2^2.
\]

The reverse detector has the identical parity property. Consequently the signed remote tail for a pair of actual span pieces satisfies

\[
\boxed{
|\langle Q_{A_M}^{\rm det},(I-z\mathcal E)^{-1}Q_{A_L}\rangle|
\leq C(LM)^{5/2}\frac{r^2}{c^4}\|A_L\|_2\|A_M\|_2.
}
\tag{12b}
\]

The polynomial range factor is summable against (5). This is a genuine use of the missing physical weight-one sector, beyond the generic source estimate (12).

## Contraction of the full local rank-one channel

Let $I$ contain $\ell$ physical sites and define the single-carrier physical channel

\[
\Phi_{I,c}(A)=\operatorname{tr}_c(W_I^\dagger A W_I).
\]

The exact finite-interval semigroup identity gives
$\mathbb E_I\theta_c^r(A)=\Phi_{I,c}^r(A)$.
Let $\mathcal R_I$ be averaging over a common physical spin rotation by $\pi$ about a uniform direction $n\in S^2$. Then

\[
\boxed{
\|\Phi_{I,c}-\mathcal R_I\|_{2\to2}
\leq C\ell c^{-1/2}.
}
\tag{13}
\]

A dimension-free proof uses spin coherent states. For an auxiliary coherent vector $|n\rangle$, the local unitary
$U_x=(1/2+\sigma_x\cdot S_c)/c$ differs, on $|n\rangle$ tensored with any physical vector, from the physical unitary $\sigma_x\cdot n$ with vector-norm error at most $C/\sqrt c$. This follows from $\langle S_c\rangle=(c-1/2)n$ and total coherent-state spin variance $c-1/2$. Telescoping the $\ell$ gates gives error $C\ell/\sqrt c$, also with an arbitrary physical spectator.

The coherent-state resolution of normalized auxiliary trace therefore gives the same bound for the induced $\infty\to\infty$ channel norm. The adjoint channel uses the reversed train, for which the proof is identical and the classical common rotation is unchanged. Duality supplies the $1\to1$ bound; interpolation proves (13).

Both channels preserve total SU(2) rank. On the entire rank-one sector, including all its multiplicities, the common-$\pi$ twirl is

\[
\mathcal R_I=-\frac13 I,
\]

because the spin-one character at angle $\pi$ is $-1$. Choose an absolute $\varepsilon_0>0$ so that $C\varepsilon_0\leq1/6$. Then

\[
\boxed{
\|\Phi_{I,c}^r|_{\mathrm{rank}\,1}\|_{2\to2}
\leq2^{-r},
\qquad \ell\leq\varepsilon_0\sqrt c.
}
\tag{14}
\]

This contraction is on the full finite-interval rank-one operator space. In particular, it retains higher Pauli weights and does not require a local-current invariant subspace.

## The covariance and its average

Consider exact-span pieces $A_L,A_M$ with $L+M\leq\varepsilon_0\sqrt c$. Their overlapping spatial translates number at most $L+M-1$. The union of each overlapping pair lies in an interval of at most that length. Equation (14) bounds the sum of those contacts by

\[
(L+M-1)2^{-r}\|A_L\|_2\|A_M\|_2.
\]

Equation (12b) bounds their complete remote tail. Sum both bounds using (5). Truncate the exact-span series at
$L\leq\lfloor\varepsilon_0\sqrt c/2\rfloor$;
the omitted susceptibility norm is $O_b(e^{-\gamma_b\sqrt c})$. Unitarity of $\theta_c$ in susceptibility controls the omitted covariance uniformly in $r$. Consequently,

\[
\boxed{
|(D_b,\theta_c^rD_b)_0|
\leq C_b\left[2^{-r}+\frac {r^2}{c^4}
+e^{-\gamma_b\sqrt c}\right],\qquad r\geq1.
}
\tag{15}
\]

The same contact and tail bounds include arbitrary spatial Fourier phases for the canonical density $A_b$. Equation (15) is stated for $D_b$ only at zero momentum, where (3) identifies the two representatives.

The exact Cesàro identity and (15) give

\[
\begin{aligned}
\|J_{n,c}\|_0^2
&=\frac1{n^2}\left[n\|D_b\|_0^2
+2\sum_{r=1}^{n-1}(n-r)
\operatorname{Re}(D_b,\theta_c^rD_b)_0\right]\\
&\leq C_b\left[\frac1n+\frac {n^2}{c^4}
+e^{-\gamma_b\sqrt c}\right].
\end{aligned}
\]

This proves (2). Taking the allowed bath size $c_n=\lceil n^{3/4}\rceil$ gives $\|J_{n,c_n}\|_0^2\leq C_b/n$, after increasing the constant to cover small $n$.

## The rectangle primitive and discrete-time bound

Total auxiliary-spin conservation in the fused $R$ matrix gives the exact rectangle identity

\[
(I-\theta_c)D_b=(I-\Theta)B_c
\]

in the zero-momentum susceptibility quotient. All boundary transformations commute. Therefore

\[
\boxed{
D_b-J_{n,c}=(I-\Theta)P_{n,c},
\qquad
P_{n,c}=\frac1n\sum_{r=0}^{n-2}(n-1-r)\theta_c^rB_c.
}
\tag{16}
\]

The exact static norm and the sum of the positive weights give

\[
\boxed{
\|P_{n,c}\|_0^2
\leq\frac{(n-1)^2}{4}\chi_c(2c^2-1)
\leq\frac{n^2c^4}{6}.
}
\tag{17}
\]

Sum (16) over $m$ iterates of $\Theta$. With $c=c_n=\lceil n^{3/4}\rceil$,

\[
\left\|\sum_{r=0}^{m-1}\Theta^rD_b\right\|_0
\leq2\|P_{n,c_n}\|_0+m\|J_{n,c_n}\|_0
\leq C_b\left[n^{5/2}+\frac m{\sqrt n}\right].
\]

Choosing $n=\lceil m^{1/3}\rceil$ proves (1) directly at every time. No Tauberian inference is needed.

There is also a spectral formulation. Put $K_b=(I-\Theta)^*(I-\Theta)$. The contraction
$S_\eta=\eta(\eta^2+K_b)^{-1/2}$ obeys
$\|S_\eta(I-\Theta)\|\leq\eta$. Equations (2), (16), and (17), with $n\asymp\eta^{-1/3}$ and $c=c_n$, imply

\[
\boxed{
\|S_\eta D_b\|_0^2\leq C_b\eta^{1/3}.
}
\tag{18}
\]

Thus the $D_b$ spectral measure of $\Theta$ satisfies
$\mu_b(\{|1-u|\leq\eta\})\leq C_b\eta^{1/3}$.
This quantifies the absence of an invariant component established in [the residual spectrum note](residual-carrier-spectrum.md). It remains compatible with that note's lower bound and does not imply absolute continuity.

Finally, write $R_m=\sum_{r<m}\Theta^rD_b$. The triangular residual primitive obeys

\[
\boxed{
\left\|\frac1N\sum_{m=0}^{N-1}R_m\right\|_0
\leq C_bN^{5/6},
\qquad
\frac1N\left\|\frac1N\sum_{m=0}^{N-1}R_m\right\|_0
\leq C_bN^{-1/6}.
}
\tag{19}
\]

For the moving primitive, integer rounding adds only its previously identified bounded conserved-spin term. The estimate is a quantitative improvement over the unqualified fixed-$b$ mean-ergodic limit. Extending its constants uniformly to growing target $b$ is a separate requirement before using it as a uniform large-carrier bootstrap.

## A quantitative moving primitive at small momentum

Choose a fixed target for which $v_b=4\chi_b$ is an integer. The choice $b=2$, $v_b=5$ suffices. Use the physical translation convention $\tau_m(S_x)=S_{x+m}$, and define

\[
\Psi=\tau_{-v_b}\theta_b,
\qquad g_{c,x}=B_{c,x+1}^z,
\]

\[
h_x=\tau_{-v_b}B_{b,x+1}^z
-\sum_{d=0}^{v_b-1}S_{x-d}^z.
\tag{20}
\]

The exact exchange identity is $\Psi S_x-S_x=h_x-h_{x-1}$. Commutation with $\theta_c$ gives the physical rectangle identity

\[
\boxed{(I-\theta_c)h=(I-\Psi)g_c.}
\tag{21}
\]

As for the original rectangle identity, applying a spatial difference proves (21); its remaining centered, translation-invariant physical $L^2$ difference vanishes. The identity consequently holds in every momentum fiber.

Let $q(k)=S^z(k)$ and use translation multiplier $e^{ik}$. The exact fiber expression is

\[
h(k)=e^{-i(v_b-1)k}B_b(k)
-\left(\sum_{d=0}^{v_b-1}e^{-idk}\right)q(k).
\]

The canonical density from (3) is

\[
A_b(k)=b^2(1-r_be^{ik})B_b(k)-v_bq(k).
\]

Their values agree at zero momentum. All displayed scalar coefficients are smooth, and the fixed-$b$ norm of $B_b(k)$ is uniformly bounded. Hence

\[
\boxed{\|h(k)-A_b(k)\|_k\leq C_b|k|.}
\tag{22}
\]

The source, detector, and contact bounds used above already include arbitrary Fourier phases. The exact-span expansion has exponentially small tails in every fiber. Therefore the same calculation proves

\[
\sup_k\left\|\frac1n\sum_{r<n}\theta_c(k)^rA_b(k)\right\|_k^2
\leq C_b\left[\frac1n+\frac {n^2}{c^4}+e^{-\gamma_b\sqrt c}\right].
\]

Set $J^h_{n,c}(k)=n^{-1}\sum_{r<n}\theta_c(k)^rh(k)$. By (22) and unitarity,

\[
\boxed{
\|J^h_{n,c}(k)\|_k^2
\leq C_b\left[\frac1n+\frac {n^2}{c^4}
+e^{-\gamma_b\sqrt c}+k^2\right].
}
\tag{23}
\]

Equation (21) gives another exact gauge,

\[
h-J^h_{n,c}=(I-\Psi)P^h_{n,c},
\qquad
P^h_{n,c}=\frac1n\sum_{r=0}^{n-2}(n-1-r)\theta_c^rg_c.
\]

The one-site shift in $g_c$ has no norm cost, so

\[
\sup_k\|P^h_{n,c}(k)\|_k^2\leq\frac{n^2c^4}{6}.
\tag{24}
\]

Sum this gauge over $m$ iterates of $\Psi(k)$, choose $c=\lceil n^{3/4}\rceil$, and then choose $n=\lceil m^{1/3}\rceil$. Equations (23)–(24) imply the uniform joint estimate

\[
\boxed{
\left\|\sum_{r=0}^{m-1}\Psi(k)^rh(k)\right\|_k
\leq C_b\left[m^{5/6}+m|k|\right].
}
\tag{25}
\]

In the notation of [the difference-current criterion](difference-current-fejer.md), the actual moving primitive is

\[
b_N^{\mathrm{mov}}(k)
=\frac1N\sum_{m=0}^{N-1}\sum_{r=0}^{m-1}\Psi(k)^rh(k).
\]

Consequently

\[
\boxed{
\frac{\|b_N^{\mathrm{mov}}(k)\|_k}{N}
\leq C_b\left[N^{-1/6}+|k|\right],
\qquad
\epsilon_b(N,\eta)
:=\sup_{|k|\leq\eta}\frac{\|b_N^{\mathrm{mov}}(k)\|_k^2}{N^2}
\leq C_b\left[N^{-1/3}+\eta^2\right].
}
\tag{26}
\]

This is a rate for the joint limit $N\to\infty$, $k\to0$, with no restriction on $N|k|$. It concerns the fixed probe $b$ and is independent of the parameter of any other commuting charge flow whose current is gauged by this primitive. The construction uses polynomial primitive norms and the existing exponential carrier tails; it does not require a narrow moving operator-support window.

## Consequence for the conditional corner criterion

The moving difference-current estimate

\[
\|J_{a,N}^{\mathrm{mov}}(k)\|_k^2\leq C_{a,b}/N
\tag{27}
\]

remains an unproved hypothesis. Equation (26) quantifies only its primitive, not the current in (27).

On a selected microscopic-to-classical diagonal, let $k=\delta^2p$ and choose $N=\lfloor\delta^{-2}L_\delta\rfloor$. For bounded $p$, (26) gives

\[
L_\delta^2\epsilon_b(N,P\delta^2)
\leq C_{b,P}\left[
\delta^{2/3}L_\delta^{5/3}
+\delta^4L_\delta^2\right].
\tag{28}
\]

Therefore an explicit sufficient compatibility window in the difference-current criterion is

\[
\boxed{
C_{a_\delta,b}\ll L_\delta\ll\delta^{-2/5}.
}
\tag{29}
\]

In particular, $C_{a_\delta,b}=o(\delta^{-2/5})$ permits such a choice, provided (27) applies throughout the required momentum interval. This replaces the previously unquantified primitive condition by a power bound. It does not prove the remaining Fejér hypothesis.

At zero momentum, (26) also sharpens the conditional Abel estimate. The current variational principle gives

\[
zG_{D_a}(0,z)
\leq C_bz^2N^{5/3}+C_{a,b}/N.
\]

Writing $\overline C_{a,b}=1+C_{a,b}$ and choosing
$N\asymp(\overline C_{a,b}/z^2)^{3/8}$ yields

\[
\boxed{
G_{D_a}(0,z)
\leq C_b\overline C_{a,b}^{5/8}z^{-1/4},
}
\tag{30}
\]

again conditional on (27). The physical-flow notation $D_a$ in (30) is that of the difference-current note and is distinct from the fixed-probe residual vector $D_b$ used in (1)–(19).
