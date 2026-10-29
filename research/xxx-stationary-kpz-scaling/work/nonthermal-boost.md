# Nonthermal giant-sector boost

Date: 2026-10-29. Status: analytical result within thermodynamic Bethe ansatz and its Euler hydrodynamic description; not independently reviewed. No numerical computation was performed. The specified quantum scaling conjecture remains unresolved.

## Result

The common giant-string drift extends from thermal states to a functional class of nonthermal occupation fields. The perturbations may have arbitrary rapidity parity. They need only be small in the supremum norm and supported in a fixed compact giant-string shell.

Let $n^0_s(h)=\sinh^2h/\sinh^2((s+1)h)$ and define

\[
n^F_s(u)=n^0_s(h)+h^2F((s+1)h,hu).
\tag{1}
\]

Let $v^F_s(u;\nu)$ be the effective velocity after adding the energy-current source $-\nu q_3$ to the TBA source for this macrostate. With the sign and normalization of $Q_3$ in [the drift note](giant-string-drift.md), the result is

\[
\boxed{
\sup_{\substack{\|F\|_\infty\leq\delta\\|\eta|\leq c\\((s+1)h,hu)\in K}}
\left|
\frac{v^F_s(u;\eta h)-v^F_s(u;0)}h-\frac{\eta}{4}
\right|\longrightarrow0.
}
\tag{2}
\]

Here $K$ is any fixed compact subset of $(0,\infty)\times\mathbb R$, and the allowed $\delta>0$ is sufficiently small as specified below. No existence of a separate limit of $v^F/h$ is needed for (2).

This is a velocity-functional statement for an infinite collection of giant modes. It does not impose a two-mode closure or Gaussian fluctuating fields. The leading giant occupations, dressed momentum, and dressed scattering kernel are unchanged by the same bias. Consequently the giant Euler equation is covariant under a common change of reference frame on this class of macrostates. Extending this result to the stochastic generator and to the microscopic quantum dynamics remains a separate task.

## Allowed field

Fix a rectangle

\[
G=[\xi_-,\xi_+]\times[-Y,Y],
\qquad 0<\xi_-<\xi_+<\infty.
\]

Take real $F\in L^\infty(G)$ and extend it by zero outside $G$. No smoothness or parity condition on $F$ is used in the dressing estimates. The theorem is uniform over the resulting ball, including $h$-dependent choices of $F$.

For small $h$, $n_s^0/h^2$ is bounded above and below by positive constants on $G$. Choose $\delta$ so that

\[
\frac12n_s^0\leq n_s^F\leq\frac32n_s^0
\tag{3}
\]

there. Outside $G$, the fillings equal $n^0$. Thus the perturbation changes the continuum of giant occupations by an order-one relative amount while leaving every fixed string species exactly thermal.

There are two further smallness conditions: the resolvent norms below must be less than one, and the dressed momentum must retain a positive lower bound on $K\cup G$. All three conditions follow by taking

\[
0<\delta<\delta_0(G,K).
\]

More explicitly, one may choose $\delta$ so that $C_G^X\delta<1/4$, $C_G^\infty\delta<1/4$, (3) holds, and

\[
\frac{C_G^\infty\delta}{1-C_G^\infty\delta}
\sup_{K\cup G}\lim_{h\to0}\frac{P_s^0(u)}{h^2}
<
\frac14\inf_{K\cup G}\lim_{h\to0}\frac{P_s^0(u)}{h^2}.
\tag{4}
\]

The constants $C_G^X,C_G^\infty$ are the operator bounds proved below. The limiting density is explicit and strictly positive on this compact set, as recorded in [the giant-string measure note](giant-string-measure.md). Condition (4) is a quantitative smallness requirement, not an assumption of closure.

These are auxiliary finite-field macrostates for studying the original zero-field problem. The task's ensemble and target limit are unchanged.

## Exact resolvent identity

Write

\[
\delta n=h^2F,\qquad
T_0^{\rm dr}=(I+Tn^0)^{-1}T,\qquad
R_F=(I+T_0^{\rm dr}\delta n)^{-1}.
\]

With $P=(p')^{\rm dr}$ and $E=(e')^{\rm dr}$, the dressing identity gives exactly

\[
P_F=R_FP_0,\qquad
E_F=R_FE_0,\qquad
T_F^{\rm dr}=R_FT_0^{\rm dr}.
\tag{5}
\]

These formulas remain valid when $F$ depends on rapidity. In particular, no commutation of rapidity differentiation with nonthermal dressing is assumed.

Let $G_h$ denote the shell in the original labels. Since $\delta n$ vanishes outside it, restriction of (5) to $G_h$ gives a closed resolvent on that shell:

\[
P_{F,G}=(I+T_{0,GG}^{\rm dr}\delta n_G)^{-1}P_{0,G},
\tag{6}
\]

and the same restricted inverse acts on $E_0$ and on every fixed-source scattering column. This shared inverse is the mechanism that transfers the thermal factorization to arbitrary $F$.

## Uniform inverse

The thermal kernel is nonnegative and satisfies

\[
0\leq T_0^{\rm dr}\leq T,\qquad
\int_{\mathbb R}T_{sj}(u)\,du\leq2\min(s,j).
\]

Consequently,

\[
\|T_{0,GG}^{\rm dr}\delta n_G\|_{\infty\to\infty}
\leq h^2\delta\sum_{j\leq\xi_+/h}2j
\leq C_G^\infty\delta.
\tag{7}
\]

The same estimate bounds the map from shell functions to any target label. Thus (6) has a uniformly bounded inverse for the stated smallness condition. Since $P_{0,G}=O(h^2)$ and $E_{0,G}=O(h^3)$,

\[
P_{F,G}=O(h^2),\qquad E_{F,G}=O(h^3).
\tag{8}
\]

The estimates and (4) also give $P_F\geq c_Kh^2$ and $E_F=O_K(h^3)$ on every compact target set under consideration.

For all-source estimates and the bias flow, use the weighted spaces from the drift note:

\[
w_s=\frac{1+sh}{(s+1)^2},\qquad z_s=h+\frac1{s+1},
\]

\[
\|f\|_{X_h}
=\max\left\{
\sup_s\frac{\|f_s\|_\infty}{w_s},
\sup_s\frac{\|f_s\|_1}{z_s}
\right\}.
\]

Let $Y_h$ use only the weighted supremum. Then

\[
\boxed{
\|T_0^{\rm dr}\delta n\|_{X_h\to X_h}
\leq C_G^X\delta
}
\tag{9}
\]

uniformly in $h$. Here is a direct bound, including the different target-string regimes. For a shell source $j$,

\[
\|\delta n_jf_j\|_\infty
\leq C_G\delta h^4\|f\|_{X_h},\qquad
\|\delta n_jf_j\|_1
\leq C_G\delta h^3\|f\|_{X_h}.
\]

If $s\leq2\xi_+/h+O(1)$, the bare kernel mass gives

\[
\|(T_0^{\rm dr}\delta n f)_s\|_\infty
\leq C_G\delta h^3\min(s,h^{-1})\|f\|_{X_h}
\leq C_G\delta w_s\|f\|_{X_h}.
\]

If $s>2\xi_+/h+O(1)$, every shell source lies below $s/2$, and the Fourier estimate in the drift note gives

\[
\|T_{0,sj}^{\rm dr}\|_\infty\leq C(j+1)^2w_s.
\]

Summing the source $L^1$ bounds proves the same weighted estimate. For every $s$, the bare kernel mass also yields

\[
\|(T_0^{\rm dr}\delta n f)_s\|_1
\leq C_G\delta h^2\min(s,h^{-1})\|f\|_{X_h}
\leq C_G\delta z_s\|f\|_{X_h}.
\]

This proves (9). Hence $R_F$ is uniformly bounded on $X_h$, and $P_F,E_F$ have uniformly bounded $X_h$ norms.

## Factorization survives the nonthermal sector

The thermal fixed-source result is

\[
T_{0,sj}^{\rm dr}(u-\lambda)
=c_jP_{0,s}(u)+r^h_{j,\lambda}(s,u),
\qquad c_j=\frac{(j+1)^2}{3\pi},
\tag{10}
\]

where, for fixed $j$ and bounded $\lambda$,

\[
\sup_{((s+1)h,hu)\in K\cup G}|r^h_{j,\lambda}(s,u)|=o(h^2).
\]

Its proof uses only the finite-string regular Green solution, and is given in [the drift note, equation (11)–(15)](giant-string-drift.md).

On the nonthermal shell, apply the same inverse in (6) to both terms:

\[
T_{F,Gj}^{\rm dr}-c_jP_{F,G}
=(I+T_{0,GG}^{\rm dr}\delta n_G)^{-1}r^h_{j,\lambda}|_G.
\tag{11}
\]

The shell inverse is bounded independently of $F$ and $h$, so the right side is still $o(h^2)$. For a target outside the shell, use

\[
T_{F,Kj}^{\rm dr}-c_jP_{F,K}
=r^h_{j,\lambda}|_K
-T_{0,KG}^{\rm dr}\delta n_G
(I+T_{0,GG}^{\rm dr}\delta n_G)^{-1}r^h_{j,\lambda}|_G.
\]

Equation (7) controls the second term. Dividing by the positive compact lower bound for $P_F$ gives

\[
\boxed{
\frac{T_{F,sj}^{\rm dr}(u,\lambda)}{P_{F,s}(u)}
\longrightarrow c_j
}
\tag{12}
\]

uniformly on compact giant targets, bounded source rapidity, and the entire allowed $F$ ball. The finite-string coefficient is unchanged by the arbitrary nonthermal right-hand sector.

Feedback to the finite-string source block is small. By symmetry of the thermal kernel and its fixed-source bound,

\[
\|P_{F,j}-P_{0,j}\|_\infty=O_j(h^4),\qquad
\|E_{F,j}-E_{0,j}\|_\infty=O_j(h^5)
\tag{13}
\]

for every fixed $j$. The corresponding $L^1$ differences are $O_j(h^3)$ and $O_j(h^4)$. For example, the correction to $P_j$ involves a kernel of size $O_j(h^2)$, a shell source $\delta nP_F=O(h^4)$, and total shell phase-space volume $O(h^{-2})$. These bounds are uniform in $F$.

## Full bias response

For any filling, the bare identity $q_3=-e'/2$ implies $q_3^{\rm dr}=-E/2$. Adding the source $-\nu q_3$ therefore gives

\[
\partial_\nu n=-\frac12n(1-n)E,
\]

\[
\partial_\nu E=\frac12T^{\rm dr}[n(1-n)E^2],\qquad
\partial_\nu P=\frac12T^{\rm dr}[n(1-n)EP].
\]

Thus at the initial nonthermal macrostate,

\[
\dot v^F_s
=\frac{1}{2P_{F,s}}T_F^{\rm dr}[n_F(1-n_F)E_F^2]_s
-\frac{v^F_s}{2P_{F,s}}T_F^{\rm dr}[n_F(1-n_F)E_FP_F]_s.
\tag{14}
\]

The source sum is uniformly controlled. The thermal column estimate and $T_F^{\rm dr}=R_FT_0^{\rm dr}$ imply

\[
\sup_\lambda
\frac{|T_{F,sj}^{\rm dr}(u,\lambda)|}{P_{F,s}(u)}
\leq C_{G,K}(j+1)^2[1+\log(j+1)]
\]

for compact giant targets. Moreover $n_F\leq C_Gn^0$, and the $X_h$ bounds yield

\[
\int n_F(1-n_F)|E_F|^2\,du
\leq C_G(j+1)^{-5},
\]

\[
\int n_F(1-n_F)|E_FP_F|\,du
\leq C_G(j+1)^{-5}.
\tag{15}
\]

The resulting majorant is $(j+1)^{-3}[1+\log(j+1)]$, which is summable. The second term of (14) vanishes because $v_F=O_K(h)$.

For each fixed source species, $n_F=n^0$, and (13) restores the thermal $P_j,E_j$ in the limit. Hence (12), (15), and dominated convergence give

\[
\dot v^F_s\longrightarrow
\frac12\sum_{j\geq1}c_jn_j^0(1-n_j^0)\int E_{0,j}^2\,du
=\frac14.
\tag{16}
\]

The last series was evaluated explicitly by Parseval and telescoping in the drift note. Thus the drift coefficient is independent of the nonthermal giant occupation field.

## Finite bias and unchanged leading data

The analytic bias-flow argument also extends uniformly over the $F$ ball. The base operator now is $T_F^{\rm dr}=R_FT_0^{\rm dr}$, and $n_F\leq C_Gn^0$. Therefore the bilinear estimate

\[
\|T_F^{\rm dr}[n_Ffg]\|_{X_h}
\leq C_G\|f\|_{Y_h}\|g\|_{X_h}
\]

has constants independent of $F,h$. The logit ODE around $n_F$ is analytic on a fixed small ball, just as in the thermal construction. It bounds $P,E$ and two bias derivatives in $X_h$ on a bias interval independent of $h$.

On compact giant labels, $P_F\geq c_Kh^2$. For $|\nu|\leq ch$,

\[
P_{F,\nu}-P_F=O_{G,K,c}(h^3),\qquad
\partial_\nu^2v^F_s=O_{G,K,c}(1).
\tag{17}
\]

Taylor's theorem together with (16) proves (2).

The leading giant field is unchanged by this transformation. Since $E_F=O_K(h^3)$ and its bias change on this interval is also $O_K(h^3)$,

\[
n_{F,\eta h}-n_F=O_{G,K,c}(h^6),\qquad
P_{F,\eta h}-P_F=O_{G,K,c}(h^3).
\tag{18}
\]

Thus $n/h^2$ and $P/h^2$ retain their leading values. The same column-resolvent estimate as in the thermal case gives, for giant source and target labels in compact sets,

\[
|T_{F,\eta h}^{\rm dr}-T_F^{\rm dr}|
\leq C_{G,K,c}h[1+\log(h^{-1})]\longrightarrow0.
\tag{19}
\]

This controls the difference even near the diagonal logarithmic kernel peak.

The proof is analytic in $F$ on a smaller complex supremum-norm ball: all estimates use the positive thermal kernel, while the nonthermal dependence enters through uniformly convergent resolvents. Consequently (2) can also be differentiated with respect to any fixed finite collection of compactly supported occupation-field directions, on smaller balls. Mixed derivatives of the boost difference with respect to these nonthermal fields tend to zero. The common shift therefore constrains nonlinear velocity-functional vertices, not only the value at a single reference state.

## Euler-generator consequence

Suppose the deterministic giant occupation dynamics is described by the GHD equation

\[
\partial_t n_s+v_s[n]\partial_x n_s=0.
\]

This is the effective hydrodynamic input, not a theorem about the microscopic long-time limit. On the scale $X=h^2x$, $\tau=h^3t$, velocities are $v=hV$ and the scaled occupations are $N=n/h^2$. Within the functional class above, a constant bias $\nu=\eta h$ induces

\[
V_\eta[N]=V_0[N]+\frac{\eta}{4},
\qquad N_\eta=N+o(1).
\tag{20}
\]

Hence, wherever the continuum giant Euler functional exists, the transformation

\[
N_\eta(X,\tau)=N_0\!\left(X-\frac{\eta}{4}\tau,\tau\right)
\tag{21}
\]

maps its unbiased evolution to the biased one. This is a common-frame covariance of the infinite giant hierarchy on a nonthermal class. The statement is local in the value of the occupation field and can be applied to spatially varying $F(X,\tau;\xi,y)$ while it remains in the specified ball. The boost parameter itself is constant; an arbitrary space-dependent bias would introduce additional evolution and gradient terms.

A subtlety remains: the leading giant occupations alone do not encode the boost parameter. The small odd change of the faster finite-string background vanishes in its unscaled thermodynamic limit but changes all rescaled giant velocities. A complete limiting state description must retain this background drift datum or its equivalent boundary condition.

## External-frame counterfamily

This distinction prevents the functional boost theorem from selecting the nonlinear coupling of a two-field model. If the slow field $\phi[N]$ is defined solely as an odd moment of the leading giant occupations, the boost leaves its local value unchanged. The translated total velocity can instead be $\phi+b$, where $b$ is the fast-background frame datum and the bias changes $b$ by $\eta/4$.

For every value of $\lambda$, consider the currents

\[
j_m=m(\phi+b),\qquad
j_\phi=\frac{m^2+\lambda\phi^2}{2}+b\phi,
\qquad b\ \text{constant}.
\tag{22}
\]

The conservation equations with these currents are covariant under

\[
m'(X,\tau)=m(X-c\tau,\tau),\qquad
\phi'(X,\tau)=\phi(X-c\tau,\tau),\qquad
b'=b+c.
\tag{23}
\]

Indeed, each time derivative acquires $-c$ times the spatial derivative of its field, while each current acquires $c$ times that field. The cancellation is independent of $\lambda$. Thus common-frame covariance with an external background parameter admits the entire coupling family.

An extra assumption is needed to turn this covariance into the stronger transformation used in [the boost note](boost-identity.md). Setting $u=\phi+b$ rewrites the second current, up to an irrelevant spatially constant term, as

\[
j_u=\frac{m^2+\lambda u^2}{2}+(1-\lambda)bu+\operatorname{const}(b).
\tag{24}
\]

Requiring a closed evolution in $(m,u)$ that is independent of the separate background $b$ would force $\lambda=1$. Neither that background-independence requirement nor the identification of a projected slow field with the transformed total velocity follows from (2). The theorem proves a common drift of the full giant velocity functional; it does not establish that the internal slow field itself shifts.

## Remaining scope

This result advances the conditional boost mechanism beyond thermal-background linear response. It does not establish the whole fluctuation generator. In particular:

* The perturbation class is small in $L^\infty$, with compact support bounded away from $\xi=0$. The singular small-string end of the giant continuum and unrestricted fluctuating occupation fields require additional control.
* Covariance of diffusion and noise must be checked using their state-dependent kernels and the actual stationary fluctuation law. Equal-time Gaussian coordinates cannot be assumed uniformly at the critical cell scale; [the critical-cell fluctuation note](critical-cell-fluctuation.md) gives a concrete constraint on that assumption.
* A projection to a two-field model must identify its transformed total velocity and justify independence from the separate fast-background frame datum. Without those additional properties, the counterfamily (22) retains arbitrary $\lambda$ despite common-frame covariance.
* No estimate here compares the resulting effective dynamics with the microscopic spin correlation on the required $t^{2/3}$ scale.

The new positive output is the functional TBA boost (2), together with the invariance of the leading giant equilibrium dressing data in (18)–(19). It supplies a precise class on which the deterministic part of the proposed hydrodynamic boost mechanism can be developed.
