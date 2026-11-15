# Finite spatial packet response under a large carrier

Date: 2026-11-15. Status: analytic consequence of the retained-factor contraction, not independently reviewed. No numerical computation was performed.

The full spatial Gram of the difference current can be bounded on a finite interval without estimating its cross terms separately. If the probe parameter satisfies $c\geq C(a+L)^2$, the actual current packet on $L$ consecutive bonds has a bounded positive probe Poisson response, uniformly in the averaging length and in a constant spectral phase. The same statement bounds the joint space–probe spectral measure on rectangles at spatial resolution $c^{-1/2}$ or coarser. The probe must grow with the spatial interval; the estimate does not give the fixed-probe susceptibility or the momentum-dependent comoving response.

## Packet and static norm

Use the difference charge and current from [the mixed-current Gram](mixed-current-source-gram.md),

\[
K_a=\frac{Q_a(0)}{2a^3\gamma_a},\qquad
D_a=H-K_a,\qquad
\gamma_a=\frac{4a^2-1}{3a^2},\qquad
J_x=j_{D_a,x}^{\alpha}.
\tag{1}
\]

Fix one Cartesian component, $a\geq1$, an integer $L\geq1$, and complex coefficients $v_0,\ldots,v_{L-1}$. Put

\[
J(v)=\sum_{x=0}^{L-1}v_xJ_x.
\tag{2}
\]

Physical currents on distinct bonds are orthogonal in the product trace, so their packet has squared norm $\|v\|_{\ell^2}^2/8$. The corrected current has the exact static covariance

\[
\langle j_{K_a,x}^{\alpha},j_{K_a,y}^{\alpha}\rangle_2
=\frac{t_a}{4a^4\gamma_a^2}r_a^{|x-y|},\qquad
r_a=1-a^{-2},\qquad
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
\tag{3}
\]

Its Fourier density is maximized at zero. Hence

\[
\boxed{
\|J(v)\|_2^2\leq M_a\|v\|_{\ell^2}^2,\qquad
M_a=\left[\frac1{\sqrt8}+
\sqrt{\frac{t_a(2a^2-1)}{4a^4\gamma_a^2}}\right]^2
\leq C.
}
\tag{4}
\]

The constant is absolute. At $a=1$, the actual difference current vanishes, although (4) does not optimize that endpoint. No spatial independence of the difference current is assumed.

## One retained factor for the whole packet

Write $U_a=\theta_{a,0}$. The exact current identity is

\[
U_aJ_x=U_aj_{H,x}^{\alpha}
-\frac1{2a^2\gamma_a}
\left.\partial_\lambda B_{a,\lambda;x+1}^{\alpha}\right|_0.
\tag{5}
\]

For a real $\epsilon$ with $0<|\epsilon|\leq1$, replace the derivative in (5) by its difference quotient and form the packet $H_\epsilon(v)$. All its terms belong to the finite retained algebra with label multiset

\[
\boxed{
(a,0),\quad(a,\epsilon),\quad
\underbrace{(1,0),\ldots,(1,0)}_{L+1\ \mathrm{copies}}.
}
\tag{6}
\]

The two carrier labels and all physical copies denote independent sequential tensor factors, including when labels coincide. To check the containment, place $(a,0)$ first: its following $L+1$ physical factors contain every $U_aj_{H,x}$ in (2). To contain $B_{a,\epsilon;x+1}$, place $x+1$ physical factors first and $(a,\epsilon)$ next; the analogous ordering contains $B_{a,0;x+1}$. The [exact retained-algebra construction](retained-carrier-channel.md) says these reorderings give the same image algebra, with their coordinates related by finite fused unitaries. This argument retains the actual half-chain tails of the derivative source.

The retained size and real-rapidity cost are

\[
A=2a+L+1,\qquad \sum_i a_i|\lambda_i|=a|\epsilon|.
\tag{7}
\]

The complete rank-one contraction from that construction therefore gives, after an absolute choice of $C_0$,

\[
c\geq C_0A^2
\quad\Longrightarrow\quad
\|\Phi_{\epsilon,c}|_{\mathrm{rank}\,1}\|_{2\to2}\leq\frac12.
\tag{8}
\]

It is uniform in the coefficients and in $\epsilon$. Each Cartesian packet is in the rank-one isotypic space; complex coefficients do not alter that fact. The repeated fresh-bath dilation then proves

\[
|\langle H_\epsilon(v),\theta_c^rH_\epsilon(v)\rangle_2|
\leq2^{-r}\|H_\epsilon(v)\|_2^2,
\qquad r\geq0.
\tag{9}
\]

At fixed $a,L,v$, the physical-$L^2$ rapidity derivative implies $H_\epsilon(v)\to U_aJ(v)$. Pass (9) to the limit, and use the commutation and tracial unitarity of $U_a$ and $\theta_c$. This gives the complete spatial-packet covariance estimate

\[
\boxed{
|\langle J(v),\theta_c^rJ(v)\rangle_2|
\leq2^{-r}\|J(v)\|_2^2,
\qquad c\geq C_0(2a+L+1)^2.
}
\tag{10}
\]

All pairs of distinct bonds in the packet are present in (10). The derivative limit is taken after a uniform finite-factor estimate and introduces no averaging-length error.

No conserved-spin projection is subtracted from $J(v)$: the full rank-one isotypic space, including every retained multiplicity, is contracted. The spatially extensive conserved total spin is not a vector in this finite retained factor. The source parameter is $a$; changing the bath $c$ changes the probe dynamics and its joint spectral measure, while leaving this source fixed.

## Positive finite spatial Gram

For any real constant phase $\phi$, integer $n\geq1$, and $0<\rho<1$, (10) and the unitary spectral theorem give

\[
\boxed{
\left\|\frac1n\sum_{r=0}^{n-1}e^{-ir\phi}\theta_c^rJ(v)\right\|_2^2
\leq\frac{3M_a}{n}\|v\|_{\ell^2}^2,
}
\tag{11}
\]

\[
\boxed{
0\leq\operatorname{Re}\left\langle J(v),
\frac{I+\rho e^{-i\phi}\theta_c}{I-\rho e^{-i\phi}\theta_c}J(v)
\right\rangle_2
\leq3M_a\|v\|_{\ell^2}^2.
}
\tag{12}
\]

Both statements require the probe condition in (10). For the normalized geometric average, (12) is equivalently

\[
\left\|(1-\rho)(I-\rho e^{-i\phi}\theta_c)^{-1}J(v)\right\|_2^2
\leq3M_a\frac{1-\rho}{1+\rho}\|v\|_{\ell^2}^2.
\tag{13}
\]

Thus the $L\times L$ spatial Gram of the positive Poisson operator has operator norm at most $3M_a$. This is stronger than applying a point estimate followed by a factor $L$ from Cauchy–Schwarz.

## Joint spectral rectangle

Let $T$ translate one physical bond, and let $\mu_{a,c}$ be the positive joint spectral measure of the commuting unitaries $(T,\theta_c)$ in $J_0$. Use angular coordinates $(k,\omega)\in\mathbb T^2$. Define the temporal Poisson kernel

\[
P_\rho(\omega-\phi)
=\frac{1-\rho^2}{|1-\rho e^{i(\omega-\phi)}|^2}.
\tag{14}
\]

The packet $v_x=L^{-1/2}e^{-ik_0x}$ in (12) gives

\[
\boxed{
\int_{\mathbb T^2}F_L(k-k_0)P_\rho(\omega-\phi)
\,d\mu_{a,c}(k,\omega)\leq3M_a,
}
\tag{15}
\]

where $F_L(u)=L^{-1}|\sum_{x=0}^{L-1}e^{ixu}|^2$ is the nonnegative Fejér kernel. The inequality holds for every $k_0,\phi,\rho$ under (10). Its Fourier polynomial has exactly the admissible $L$ consecutive coefficients.

On $|k-k_0|\leq L^{-1}$ one has $F_L(k-k_0)\geq c_1L$. For an arc $J$ of angular length $0<h\leq1$, centered at $\phi$, choose $\rho=1-h$; then $P_\rho\geq c_2/h$ on $J$ (with the endpoint $h=1$ interpreted by continuity). Positivity in (15) proves

\[
\mu_{a,c}\bigl(\{|k-k_0|\leq L^{-1}\}\times J\bigr)
\leq CM_a\frac{|J|}{L}.
\tag{16}
\]

Covering a general spatial arc $I$ by at most $C(L|I|+1)$ such intervals gives

\[
\boxed{
\mu_{a,c}(I\times J)
\leq CM_a\left(|I|+L^{-1}\right)|J|,
\qquad c\geq C_0(2a+L+1)^2.
}
\tag{17}
\]

Larger temporal arcs follow by a bounded subdivision. All angular-normalization factors are absorbed in $C$. In particular, if $c\geq C_1(a+1)^2$ with a sufficiently large absolute $C_1$, one may choose $L$ proportional to $\sqrt c$ and obtain

\[
\boxed{
\mu_{a,c}(I\times J)
\leq C\left(|I|+c^{-1/2}\right)|J|.
}
\tag{18}
\]

This bounds temporal spectral concentration at every resolution, uniformly over spatial intervals of width at least order $c^{-1/2}$. It does not rule out narrower spatial concentration. The rectangle estimate is a positive joint-spectrum statement, rather than an absolute sum of space–probe correlations.

## Comoving limitation

The moving transformation used in the current criterion is $\Psi=T^{-v_c}\theta_c$ when the drift $v_c=4\chi_c=(4c^2-1)/3$ is an integer. Its near-unit phase condition is $\omega-v_ck\approx0$. Equation (12) permits a constant phase $\phi$, while this condition requires a phase varying with $k$.

Over one spatial interval of width $L^{-1}$, the moving phase varies by order $v_c/L$. To control a narrow temporal strip of width $\epsilon$ by rectangles of comparable temporal width through (17), one would need $L\gtrsim v_c/\epsilon$. The retained-factor condition permits only $L=O(\sqrt c)$. Since $v_c$ grows quadratically in $c$, these sufficient requirements do not overlap for large $c$ and $\epsilon\leq1$. Covering the slanted strip by much wider temporal rectangles loses the small factor $\epsilon$.

This is a limitation of the rectangular argument, not a lower bound on the actual comoving response. The same issue appears directly at the operator level: the supports of $T^{-rv_c}J(v)$ move with $r$, so they do not stay inside the retained list (6) uniformly in the iteration count. A unit scalar phase cannot replace those spatial shifts in the packet Hilbert space.

More quantitatively, for any real slope $v$ on a chosen angular coordinate arc, let
\[
\mathcal S_{I,v,\epsilon}
=\{(k,\omega):k\in I,\ \operatorname{dist}(\omega-vk,2\pi\mathbb Z)\leq\epsilon\}.
\]
Partition $I$ into intervals of length at most $L^{-1}$. On each interval the strip is contained in a temporal arc of length at most $C(\epsilon+|v|/L)$, or in the whole temporal circle if this exceeds its circumference. Equation (17), together with the static spatial density bound (4), gives
\[
\boxed{
\mu_{a,c}(\mathcal S_{I,v,\epsilon})
\leq CM_a\min\left\{
|I|,\ (|I|+L^{-1})\min\{1,\epsilon+|v|/L\}
\right\}.
}
\tag{19}
\]
Thus this method resolves a slope $v$ only above temporal width of order $|v|/L$. With $L\asymp\sqrt c$ and the centered drift $v_c\asymp c^2$, that width grows as $c^{3/2}$, so (19) reduces to its static bound. This quantifies the missing comoving gain without claiming a divergence of the actual response.

The established result is therefore full finite-packet spatial control and the joint rectangle bound (18). A fixed-probe susceptibility theorem or a bound along the comoving spectral curve still requires spatial information below this resolution, or cancellation specific to that curve.
