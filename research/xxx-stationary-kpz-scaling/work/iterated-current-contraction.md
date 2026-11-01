# A full-tail contraction estimate for a transported radial current

Date: 2026-11-01. Status: analytic large-carrier estimate with an explicit localization remainder, not independently reviewed. No numerical computation was performed.

The special radial current admits a sharper large-carrier comparison than a general local observable. Its finite moments just above two control replacement of the carrier by an independent one through a reverse-martingale estimate. Grouping the overlapping spatial translates before applying Cauchy–Schwarz then reduces the susceptibility cost from the square of the localization length to its first power. The complete remote source and detector tail obeys the same improved bound.

The result below applies to the actual current after any finite product of commuting positive-label averages. Its remaining input is a quantitative local approximation of that particular source, with its conserved-spin contact removed. The estimate retains this error explicitly. A separate finite-packet lemma states exactly what localization and small susceptibility must provide to control a growing spin packet.

## Current and transported source

Work on the iid unit-spin chain, with index shift denoted by $T$ and the zero-rapidity positive-label transformation of radius $R$ denoted by $\mathcal T_R$. For $\eta=1+\epsilon$, $0<\epsilon\leq1/2$, put

\[
h_\epsilon=\frac{\eta(N_{\eta,0}-\eta N_{1,0})}{\epsilon},
\qquad
\ell_\epsilon=\log(e/\epsilon).
\tag{1}
\]

This is the coalescing current in [the large-radius bond calculation](large-radius-bond-current.md). For a finite sequence $R_0,\ldots,R_{k-1}\geq3$, define

\[
\mathcal M_R=\frac{I+\mathcal T_R}{2},
\qquad
P_k=\mathcal M_{R_{k-1}}\cdots\mathcal M_{R_0},
\qquad
H=P_kh_\epsilon,
\qquad
A=1+\sum_{i<k}R_i.
\tag{2}
\]

Empty products are allowed. All norms below include the three vector components. The transformation $P_k$ is a convex average of commuting measure-preserving maps, and it commutes with index translations.

The exact coalescing-carrier angle law gives

\[
\mathbb P(|h_\epsilon|>t)\leq\frac{C}{1+t^2},
\qquad |h_\epsilon|\leq C/\epsilon.
\tag{3}
\]

For example, the relative distance $r=|N_{\eta,0}-N_{1,0}|$ has density proportional to $\epsilon^2r/(\epsilon^2+\eta r^2)^2$, while $|h_\epsilon|\leq C(1+r/\epsilon)$. With

\[
p_\epsilon=2+\ell_\epsilon^{-1},
\qquad
q_\epsilon=\frac{2p_\epsilon}{p_\epsilon-2},
\]

integration of (3) therefore proves

\[
\boxed{
\|H\|_{p_\epsilon}\leq\|h_\epsilon\|_{p_\epsilon}
\leq C\sqrt{\ell_\epsilon},
\qquad q_\epsilon\leq C\ell_\epsilon.
}
\tag{4}
\]

The slight excess over the second moment is chosen as a function of the displacement. No constant uniform over a fixed exponent above two is asserted.

## Commutation preserves the relative rotation estimate

Let $S\geq2\max(2,R_0,\ldots,R_{k-1})$ and $m=N_{S,0}$. The pointwise estimate from the large-radius bond calculation is

\[
|\mathcal T_Sh_\epsilon-O_mh_\epsilon|
\leq\frac C S(1+|h_\epsilon|),
\qquad O_m=2mm^{\mathsf T}-I.
\tag{5}
\]

The same-input companion relation also gives, for each $R\leq S/2$,

\[
|\mathcal T_RN_{S,0}-N_{S,0}|\leq CR/S.
\tag{6}
\]

Indeed its half-turn axis is $SN_{S,0}-RN_{R,0}$, whose direction differs from $N_{S,0}$ by $O(R/S)$. A half-turn about that nearly parallel axis changes $N_{S,0}$ by the same order.

Apply (5) after each word occurring in the convex expansion of $P_k$. Commutation moves $\mathcal T_S$ past that word, and telescoping (6) compares its transported carrier with $m$. The Lipschitz bound for $m\mapsto O_m$ consequently gives

\[
\boxed{
\|\mathcal T_SH-O_mH\|_p
\leq\frac{CA}{S}(1+\|h_\epsilon\|_p),
\qquad p\geq1.
}
\tag{7}
\]

Here only finite moments are used. In particular, no differentiation of a singular current or of a long word appears in this estimate.

## Carrier displacement across a block

Write $m_j=N_{S,0}(T^jW)$. The backward carrier recursion has

\[
\mathbb E[m_j\mid m_{j+1}]=\kappa_Sm_{j+1},
\qquad
1-\kappa_S\leq C/S^2,
\qquad
|m_j-m_{j+1}|\leq C/S.
\tag{8}
\]

These are the exact conditional-mean and increment bounds in [the large-radius calculation](large-radius-bond-current.md). When the spins are exposed from the right endpoint of a block toward its left endpoint, $m_j-\kappa_Sm_{j+1}$ is a reverse martingale difference with magnitude at most $C/S$. Conditional exponential bounds for its three coordinates, followed by integration of the resulting Gaussian tail, give

\[
\boxed{
\|m_0-m_D\|_q
\leq C\frac{\sqrt{qD}}S+C\frac D{S^2},
\qquad q\geq2,\quad D\geq1.
}
\tag{9}
\]

The second term is the accumulated drift $(\kappa_S-1)\sum_{j<D}m_{j+1}$. No independence from the current is required.

Hölder's inequality with (4) now gives the useful replacement estimate

\[
\boxed{
\|(O_{m_0}-O_{m_D})H\|_2
\leq C\left[
\frac{\sqrt D\,\ell_\epsilon}{S}
+\frac{D\sqrt{\ell_\epsilon}}{S^2}
\right].
}
\tag{10}
\]

Combining (7) and (10) yields

\[
\boxed{
\|\mathcal T_SH-O_{m_D}H\|_2
\leq C\left[
\frac{A\sqrt{\ell_\epsilon}}S
+\frac{\sqrt D\,\ell_\epsilon}S
+\frac{D\sqrt{\ell_\epsilon}}{S^2}
\right].
}
\tag{11}
\]

## A block-spin detector estimate

The remote detector needs an estimate for a sum of output spins, rather than a separate supremum bound at every site. Let

\[
s_L=\sum_{j=0}^{L-1}n_j,
\qquad s'_L=\sum_{j=0}^{L-1}\mathcal T_Sn_j.
\]

Then

\[
\boxed{\|s'_L-O_{m_L}s_L\|_2\leq CL/S.}
\tag{12}
\]

Here is a direct proof. The exact one-site map implies

\[
\delta_j:=n'_j-O_{m_{j+1}}n_j,
\qquad |\delta_j|\leq C/S,
\qquad
\mathbb E[\delta_j\mid\text{future after }j]
=S(1-\kappa_S)m_{j+1}.
\]

Thus the sum of the centered $\delta_j$ has norm at most $C\sqrt L/S$, and its drift sum has norm at most $CL/S$. The remaining summands

\[
(O_{m_{j+1}}-O_{m_L})n_j
\]

are reverse martingale differences because $n_j$ is fresh and centered conditional on the future. Their squared norms sum to at most

\[
C\sum_{j<L}\mathbb E|m_{j+1}-m_L|^2
\leq C\sum_{j<L}\frac{L-j-1}{S^2}
\leq CL^2/S^2.
\]

The middle bound also follows exactly from $\mathbb E[m_{j+1}\cdot m_L]=\kappa_S^{L-j-1}$. Adding these estimates proves (12) for every $L\geq1$.

## A local source with zero conserved-spin contact

Let $F$ be a centered rotation-covariant vector function of $n_0,\ldots,n_{L-1}$ satisfying

\[
\mathbb E[F\cdot s_L]=0.
\tag{13}
\]

Let $K_F(k)$ be its summed-component spatial spectral density, so that

\[
\chi(F)=K_F(0)=\sum_{j\in\mathbb Z}\mathbb E[F\cdot T^jF].
\]

Assume $\sup_kK_F(k)\leq B^2$. Let

\[
E=\max_{D\in\{L,2L\}}
\|\mathcal T_SF-O_{m_D}F\|_2.
\tag{14}
\]

The exact complete mixed susceptibility obeys

\[
\boxed{
\left|\chi(F,\mathcal T_SF)+\frac13\chi(F)\right|
\leq C\sqrt L\,B E\left(1+\frac LS\right).
}
\tag{15}
\]

To prove the overlapping part, group its translates as $V=\sum_{j=-L+1}^{L-1}T^jF$. The spectral density bound gives $\|V\|_2\leq C\sqrt L B$. The carrier $m_{2L}$ is independent of every spin retained in $V$ and $F$. Since $\mathbb EO_{m_{2L}}=-I/3$,

\[
\left|\sum_{|j|<L}\mathbb E[(T^jF)\cdot\mathcal T_SF]
+\frac13\chi(F)\right|
\leq C\sqrt L B E.
\tag{16}
\]

This grouping is essential: summing separate Cauchy–Schwarz bounds would lose an additional square root of the block length.

For the remote part define

\[
\mathbb E[\mathcal T_SF\mid m_L=m]=\alpha m,
\qquad \beta=\mathbb E[F\cdot m_0].
\]

The finite-block Burke law makes the output spins independent of $m_0$ and the input spins independent of $m_L$. Summing the exact spin exchanges gives $s'_L=s_L+S(m_L-m_0)$. Using (13) on both the input and output blocks yields

\[
S\alpha=-\mathbb E[(\mathcal T_SF)\cdot s_L],
\qquad
S\beta=-\mathbb E[F\cdot s'_L].
\tag{17}
\]

The first relation, independent rotation, and $\|s_L\|_2=\sqrt L$ give $|\alpha|\leq\sqrt L E/S$. The second relation and (12) give $|\beta|\leq CL\|F\|_2/S^2$. For $j\geq L$, exact rank-one propagation through the independent gap gives

\[
\mathbb E[(T^jF)\cdot\mathcal T_SF]
=\alpha\beta\kappa_S^{j-L}.
\tag{18}
\]

The terms with $j\leq-L$ vanish by independence. Since $(1-\kappa_S)^{-1}\leq CS^2$, the entire remote sum has absolute value at most $CL^{3/2}\|F\|_2E/S$. Finally $\|F\|_2\leq B$, proving (15). No remote term has been discarded.

## Consequence for the actual transported radial source

Suppose $F$ satisfies (13), is supported on $L$ sites, and approximates $H$ from (2), with

\[
\delta=\|H-F\|_2,
\qquad \sup_kK_F(k)\leq C\ell_\epsilon.
\tag{19}
\]

For $S\geq\max(L,2\max_iR_i,4)$, equations (11) and (14) give

\[
E\leq2\delta+C\left[
\frac{A\sqrt{\ell_\epsilon}}S
+\frac{\sqrt L\,\ell_\epsilon}S
+\frac{L\sqrt{\ell_\epsilon}}{S^2}
\right].
\]

Combining this with (15) proves the explicit estimate

\[
\boxed{
\begin{aligned}
\left|\chi(F,\mathcal T_SF)+\frac13\chi(F)\right|
\leq C\bigg[
&\sqrt{L\ell_\epsilon}\,\delta
+\frac{A\sqrt L\,\ell_\epsilon}S\\
&+\frac{L\ell_\epsilon^{3/2}}S
+\frac{L^{3/2}\ell_\epsilon}{S^2}
\bigg].
\end{aligned}
}
\tag{20}
\]

The same right side, divided by two, controls $|\chi(\mathcal M_SF)-\chi(F)/3|$. In particular, when $A\leq\sqrt L$, the leading large-carrier error is $CL\ell_\epsilon^{3/2}/S$. A localization length of order $R_{\max}^2$ times logarithms therefore requires a new radius of that same order times logarithms, rather than its square.

For the actual $H$, let $\zeta$ bound the spatial-fiber norm of $H-F$ uniformly in momentum. Then the susceptibility triangle inequality transfers (20) from $F$ to $H$ with an additional error at most $C\zeta\sqrt{\ell_\epsilon}+C\zeta^2$, provided $H$ has spatial spectral density at most $C\ell_\epsilon$. That density bound is preserved by every factor in (2), since those contractions commute with index translations. This transfer requires a spatial-fiber error bound; an ordinary point norm alone is insufficient.

## From local susceptibility to a growing packet

The following static estimate makes the required finite-momentum passage explicit. For every centered $F$ supported on $L$ consecutive iid spins,

\[
\boxed{
\left|\sqrt{K_F(k)}-\sqrt{K_F(0)}\right|
\leq C|k|L^{3/2}\|F\|_2,
\qquad -\pi\leq k\leq\pi.
}
\tag{21}
\]

To prove it, decompose $F$ orthogonally according to its occupied subsets of sites. Group subsets having the same shape up to translation. If $f_{a,j}$ are the canonical Hilbert-space vectors for one such shape, its spectral contribution is $\|\sum_j e^{ikj}f_{a,j}\|^2$. The direct sum over shapes represents $\sqrt{K_F(k)}$ as a Hilbert norm. The triangle inequality and

\[
\left\|\sum_j(e^{ikj}-1)f_{a,j}\right\|
\leq |k|\left(\sum_{j<L}j^2\right)^{1/2}
\left(\sum_j\|f_{a,j}\|^2\right)^{1/2}
\]

give (21) after summing the squared orthogonal coefficients. No lower bound on $K_F(0)$ is needed.

For $a_j=N^{-1/2}f(j/N)$ and $F_N(f)=\sum_ja_jT^jF$, the exact packet consequence is

\[
\boxed{
\|F_N(f)\|_2
\leq \sqrt{\chi(F)}\,\|a\|_{\ell^2}
+C L^{3/2}\|F\|_2\,\|\Delta a\|_{\ell^2}
\leq \sqrt{\chi(F)}\,\|a\|_{\ell^2}
+\frac{C_f L^{3/2}}N\|F\|_2.
}
\tag{22}
\]

The first inequality follows by the spatial Fourier representation, (21), and $|k|\leq C|1-e^{ik}|$ on the circle. It includes all sampling effects through the displayed discrete norms.

A useful sufficient localization hypothesis is

\[
\|H-\mathbb E[H\mid n_0,\ldots,n_{l-1}]\|_2
\leq A_0e^{-cl/\ell_0}.
\tag{23}
\]

For $L\geq\ell_0$, decompose the remaining tail into differences of conditional expectations on blocks of lengths $L,2L,4L,\ldots$. A centered source supported on $r$ sites has fiber norm at most $\sqrt{2r}\|F\|_2$. Summing the dyadic differences therefore gives

\[
\boxed{
\sup_k\sqrt{K_{H-F_L}(k)}
\leq C A_0\sqrt L\,e^{-c'L/\ell_0},
\quad F_L=\mathbb E[H\mid n_0,\ldots,n_{L-1}].
}
\tag{24}
\]

The same bound controls every normalized packet tail uniformly in $N$, up to its sampled profile norm. Conserved-spin contact can be removed separately by subtracting $a_Ln_0$, where $a_L=\mathbb E[F_L\cdot s_L]$; this adds $|a_L|$ to the fiber error. If the full source has zero total contact, future measurability and (23) give $|a_L|\leq CA_0\ell_0e^{-cL/\ell_0}$.

Thus small susceptibility plus localization with $L=N^{o(1)}$ and a vanishing tail error gives a genuine small packet residual through (22). Equations (20) and (24) specify the quantitative inputs for an iteration. They do not replace a proof of (23) with constants uniform in the particular growing words, nor do they by themselves complete the shrinking-radius Euler theorem.
