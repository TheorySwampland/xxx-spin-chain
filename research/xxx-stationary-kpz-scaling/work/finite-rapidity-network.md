# A finite RLL network for centered rapidity covariance

Date: 2026-11-01. Status: exact finite-network representation, not independently reviewed. No numerical computation was performed.

A centered rapidity word of $m$ steps, tested against cut-spin packets supported on $[-M,M]$, has an exact representation on $2m+2M+1$ independent auxiliary spins. The representation uses precisely $m(m+2M+1)$ adjacent checked-$R$ gates. It is a finite normalized trace and involves no remaining spatial tail or thermodynamic limit. Its classical counterpart is a finite product-sphere integral with the same gate sequence.

This identifies the finite object needed by [the uniform time discretization](uniform-rapidity-discretization.md). No quantitative large-spin estimate for this growing network is proved here.

The subsequent [growing-spin comparison](growing-spin-classical-comparison.md) uses this exact network with an explicit polynomial approximation of each quantum vertex. It obtains a conservative joint large-spin and growing-time window; the network identity itself requires no such limiting estimate.

## Cut word and product trace

Fix $a=s+1/2\geq1$, and abbreviate

\[
\theta_\lambda=\theta_{s,\lambda},\qquad
B_\lambda=B_{s,\lambda;0},\qquad
n_j=\frac{\theta_0^jB_0}{a}.
\tag{1}
\]

All spins in this note have the same auxiliary size. Let $w=(\lambda_0,\ldots,\lambda_{L-1})$ be a finite ordered rapidity word. Its sequential cut factors are

\[
\boxed{
C_j(w)=\theta_{\lambda_0}\cdots\theta_{\lambda_{j-1}}(B_{\lambda_j}),
\qquad 0\leq j<L.
}
\tag{2}
\]

The empty prefix is the identity. Iteration of the exact half-chain factorization gives commuting spin-$s$ algebras with independent normalized traces:

\[
\operatorname{alg}(C_0(w),\ldots,C_{L-1}(w))
\cong\bigotimes_{j=0}^{L-1}M_{2a},
\qquad
\tau=\bigotimes_{j=0}^{L-1}\frac{\operatorname{Tr}}{2a}.
\tag{3}
\]

The remaining physical half-chain factor is retained by the factorization but does not occur in the observables constructed below. Equation (3) follows for mixed rapidities just as for identical ones: extract the first carrier, apply its trace-preserving transformation to the next half-chain factorization, and repeat finitely many times. See [the cut-chain recoding](cut-rapidity-chain.md) and its referenced half-chain decomposition.

## One adjacent exchange

Suppose positions $i,i+1$ of $w$ carry $(\lambda,\mu)$, and let $w'$ exchange those two labels. The exact two-carrier refactorization gives

\[
\begin{aligned}
C_i(w')&=V_i(w)C_i(w)V_i(w)^*,\\
C_{i+1}(w')&=V_i(w)C_{i+1}(w)V_i(w)^*,
\end{aligned}
\]

\[
\boxed{
V_i(w)=\check R_{aa}\bigl(\lambda-\mu;C_i(w),C_{i+1}(w)\bigr),
\qquad
\check R_{aa}(\zeta)=\mathsf P R_{aa}(\zeta).
}
\tag{4}
\]

The convention is the one fixed in [the exact rapidity-chain identity](cut-rapidity-chain.md#exact-two-carrier-refactorization). In particular $\check R_{aa}(0)=I$. The carrier prefix preceding $i$ is a trace-preserving automorphism, so it simply transports the two-carrier identity to the pair in (4).

Every earlier factor is unchanged by its definition. Every later factor is also unchanged because all $\theta_\lambda$ commute and its prefix contains both exchanged transformations. Finally, $V_i(w)$ belongs to the two adjacent factor algebras and commutes with all the other product factors in (3). Thus (4) is one common inner conjugation of the entire tuple, not merely an identity of its two marginal laws.

Choose canonical spin generators $S_0,\ldots,S_{L-1}$ for the initial word's tensor product. If a sequence of exchanges has already produced

\[
C_j(w_r)=\iota\bigl(\mathcal V_rS_j\mathcal V_r^*\bigr),
\]

then its next gate, at positions $i,i+1$, is

\[
V_i(w_r)=\iota\bigl(\mathcal V_r v_i\mathcal V_r^*\bigr),
\qquad v_i=\check R_{aa}(\lambda-\mu;S_i,S_{i+1}).
\]

Consequently

\[
\boxed{\mathcal V_{r+1}=\mathcal V_rv_i.}
\tag{5}
\]

This fixes the product orientation: in the matrix product $\mathcal V$, gates are written from left to right in the order of the exchanges. Conjugation by that product has the usual right-to-left action on an observable. The rule (5) avoids replacing a gate expressed in the current cut coordinates by the wrong matrix multiplication order.

## A rectangle containing both sources

Let $h\in\mathbb R$ and $m,M$ be nonnegative integers. Put

\[
\lambda_h=ah,\qquad
U_{a,h}=\theta_{\lambda_h}\theta_0^{-1},\qquad
K=m+2M+1,\qquad L=m+K=2m+2M+1.
\tag{6}
\]

Take the initial and final words

\[
w=(\lambda_h^m,0^K),\qquad
w'=(0^K,\lambda_h^m).
\tag{7}
\]

Here powers denote repetitions of a label. Starting from $w$, move its first zero left across all $m$ nonzero labels, then move its second zero left across those labels, and continue. With zero-based positions, the explicit swap sequence is

\[
\boxed{
q=0,1,\ldots,K-1,
\qquad i=q+m-1,q+m-2,\ldots,q.
}
\tag{8}
\]

Each exchanged pair is $(\lambda_h,0)$, so every canonical gate is $\check R_{aa}(ah)$ on the indicated neighboring sites. There are exactly

\[
\boxed{G=mK=m(m+2M+1)}
\tag{9}
\]

gates. Let $\mathcal V_{a,h;m,M}$ be their product in the orientation (5). When $m=0$ it is the identity.

For $j,l\in[-M,M]$, use trace invariance to apply the common transformation $\theta_0^{m+M}$ to both observables in a centered covariance. Since all transformations commute,

\[
\begin{aligned}
\tau\!\left[(n_j^\alpha)^*U_{a,h}^m n_l^\beta\right]
={}&\frac1{a^2}\tau\!\left[
\bigl(\theta_0^{m+M+j}B_0^\alpha\bigr)^*
\theta_{\lambda_h}^m\theta_0^{M+l}B_0^\beta
\right].
\end{aligned}
\tag{10}
\]

The first factor is $C_r(w')$, with $r=m+M+j<K$. The second is $C_s(w)$, with $s=m+M+l\in[m,m+2M]$. Both belong to the finite factor algebra of (3). Equations (4)–(5) therefore prove the exact finite trace formula

\[
\boxed{
\tau\!\left[(n_j^\alpha)^*U_{a,h}^m n_l^\beta\right]
=\tau_{a,L}\!\left[
\left(\mathcal V_{a,h;m,M}\frac{S_{m+M+j}^\alpha}{a}
\mathcal V_{a,h;m,M}^*\right)^*
\frac{S_{m+M+l}^\beta}{a}
\right],
}
\tag{11}
\]

where $\tau_{a,L}=(2a)^{-L}\operatorname{Tr}$. No large-chain approximation appears in (11). The exact stationary cut factorization has already removed the exterior degrees of freedom.

The sign of the rapidity is fixed by the sorting direction. If a local update is instead denoted by $F_h=R_{aa}(-ah)R_{aa}(0)^*$, then

\[
\boxed{\check R_{aa}(ah)=F_{-h}.}
\tag{12}
\]

Thus the circuit (8) uses $F_{-h}$ in that convention. Reversing every exchange uses the inverse circuit and changes the sign. Scalar phases of a gate are immaterial to (11).

## Packet normalization and truncation

Let $f_j,g_j$ vanish outside $[-M,M]$, and set

\[
\eta_a=\frac{a^2-1/4}{3a^2},\qquad
Z_{a,N}(f)=\frac1{\sqrt{\eta_aN}}\sum_{j=-M}^M f_jn_j^z,
\]

\[
Y_{a,N}^{m,M}(f)=\frac1{\sqrt{\eta_aN}}
\sum_{j=-M}^Mf_j\frac{S_{m+M+j}^z}{a}.
\tag{13}
\]

Their exact squared norms are

\[
\boxed{
\|Z_{a,N}(f)\|_2^2
=\|Y_{a,N}^{m,M}(f)\|_{2,\tau_{a,L}}^2
=\frac1N\sum_{j=-M}^M|f_j|^2.
}
\tag{14}
\]

Summing (11) gives

\[
\boxed{
\tau\!\left[Z_{a,N}(f)^*U_{a,h}^mZ_{a,N}(g)\right]
=\tau_{a,L}\!\left[
\left(\mathcal V_{a,h;m,M}Y_{a,N}^{m,M}(f)
\mathcal V_{a,h;m,M}^*\right)^*
Y_{a,N}^{m,M}(g)\right].
}
\tag{15}
\]

Both packet sources occupy the same block $[m,m+2M]$ of the canonical tensor product. The entire circuit is common to all terms of the two packets, so a separate network for every pair $(j,l)$ is unnecessary.

For sampled Schwartz profiles, take $f_j=f(j/N)$ and truncate at $M=\lceil RN\rceil$. Equation (14) gives the exact truncation norm

\[
\|Z_{a,N}(f)-Z_{a,N}(f\mathbf1_{[-M,M]})\|_2^2
=\frac1N\sum_{|j|>M}|f(j/N)|^2.
\tag{16}
\]

It tends to zero as $R\to\infty$, uniformly in $a$ and uniformly for $N\geq1$, by Schwartz decay and an elementary sum bound. Isometry of $U_{a,h}^m$ makes the corresponding covariance error uniform in $h$ and $m$. Thus one may use the finite network at each fixed packet cutoff $R$ and remove that cutoff afterward. Compact support is exact at the network stage rather than an implicit infinite tensor product.

## Classical network

At unit carrier radius, let $T_y=\mathcal T_{1,y}$ and let $N_y$ be its cut spin. The [classical refactorization](orientation-refactorization.md) gives the same commuting transformations, independent sequential cut law, and adjacent exchange identity. Repeat (2) with $\theta_\lambda,B_\lambda/a$ replaced by $T_y,N_y$.

For two independent unit vectors $(n,m)$ and the ordered labels $(h,0)$, the checked exchange sends the old coordinate slots to

\[
\boxed{
\mathscr C_h(n,m)=\bigl(n+\Delta_h(n,m),m-\Delta_h(n,m)\bigr),
\qquad
\Delta_h(n,m)=
\frac{h^2(m-n)-2h\,n\times m}{h^2+|n+m|^2}.
}
\tag{17}
\]

This is the ordered pair $(q',p')$ of the refactorization formula, rather than its label-attached pair $(p',q')$. It approaches the identity at $h=0$ away from the antipodal set; defining $\mathscr C_0$ to be the identity everywhere fixes the zero-step convention. For $h\ne0$ its denominator is at least $h^2$, so the map is smooth on the whole sphere product. It preserves the product uniform measure and is invertible, with inverse $\mathscr C_{-h}$.

Apply (17) in the order of the swaps (8) to an initial tuple $(x_0,\ldots,x_{L-1})$ of independent uniform unit vectors, and denote the final tuple by $x'$. The same argument as (10)–(11) proves

\[
\boxed{
\mathbb E\!\left[n_j^\alpha\,
(T_hT_0^{-1})^mn_l^\beta\right]
=\int (x'_{m+M+j})^\alpha
(x_{m+M+l})^\beta\prod_{r=0}^{L-1}d\omega(x_r).
}
\tag{18}
\]

The quantum gate sign in (12) and the cross-product sign in (17) describe the same sorting direction. The classical normalized packet is $\sqrt{3/N}\sum_jf_jn_j^z$, with squared norm $N^{-1}\sum_j|f_j|^2$. Its finite integral and tail truncation are therefore the exact counterparts of (14)–(16).

At every fixed $m,M,h$, (11) and (18) expose a finite quantum-to-classical comparison. They retain all intermediate spin degrees of freedom and all returns to a source; no one-spin compression is iterated. In particular, the network does not replace coherent gate evolution by independent stochastic resampling.

## Size at the critical discretization

The discretization in [the uniform rapidity note](uniform-rapidity-discretization.md) uses, for any fixed $\zeta>0$,

\[
h_N=N^{-5-\zeta},\qquad
m_N(T)=\lfloor TN^{13/2+\zeta}\rfloor,
\qquad M_N=\lceil RN\rceil.
\tag{19}
\]

At fixed $R,T_0$, the exact representation above consequently uses

\[
\boxed{
L_N=O_{R,T_0}(N^{13/2+\zeta}),\qquad
G_N=O_{R,T_0}(N^{13+2\zeta})
\quad(0\leq T\leq T_0).
}
\tag{20}
\]

The corresponding time-discretization covariance error is already bounded uniformly in $a$ by $O(N^{-\zeta/15})$. What remains here is a quantitative semiclassical estimate for the finite traces (15), compared with the finite integrals (18), jointly in the spin size, the gate count, and the shrinking rapidity. The exact finite-network construction establishes neither that estimate nor the stationary KPZ profile.
