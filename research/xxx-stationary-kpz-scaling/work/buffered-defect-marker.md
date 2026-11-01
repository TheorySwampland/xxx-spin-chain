# A buffered spectral marker for the actual chiral chain

Date: 2026-11-01. Status: deterministic local theorem for the actual open-window evolution, not independently reviewed. No numerical computation was performed.

The near-rank-one trace zero can be used without replacing an interval of the infinite chain by periodic dynamics. At this zero the full transfer matrix is small relative to the trace derivative, because the two regular buffers suppress its nonleading singular directions. The exact open-window Lax equation therefore gives an explicit small drift of the zero. This is a theorem up to loss of the stated regular-window conditions; it does not itself estimate that loss probability or prove the rapid-return bound.

The source-sensitive root estimate also identifies the same marker through an adjacent two-gap crossover. Its local error is a positive power of the defect scale even when each of the two small gap amplitudes is of order the square root of that scale.

## Open-window connection

Use the actual selected chiral trajectory

\[
\dot n_j=\kappa(a_{j-1}-a_j),\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

Write $L_j(q)=qI+n_j\cdot\sigma$. Analytic continuation of [the chiral time connection](flat-frame-response.md), or direct Pauli multiplication, gives

\[
\boxed{
C_j(q)=\frac{\kappa(q a_{j-1}+i g_{j-1})\cdot\sigma}{1-q^2},
\qquad
\dot L_j=C_{j+1}L_j-L_jC_j.
}
\tag{2}
\]

For a fixed physical window $[A,B]$, set

\[
P(q)=L_B(q)\cdots L_A(q),\qquad \tau(q)=\operatorname{tr}P(q).
\]

Then, along the actual dynamics,

\[
\boxed{
\dot\tau(q)=\operatorname{tr}[(C_{B+1}(q)-C_A(q))P(q)].
}
\tag{3}
\]

No endpoint identification is imposed. Although the connection in (2) is singular at $q=1$, the left side of (3) is a polynomial; estimates below are first made away from that point and then extended when appropriate.

## A stopped-window hypothesis

At one time, distinguish adjacent spins $u,v$ inside the window and let $p,w$ be their immediate left and right neighbors. There are $\ell_L\geq1$ spins in the left buffer, ending at $p$, and $\ell_R\geq1$ in the right buffer, beginning at $w$. Set

\[
M=\ell_L+\ell_R,\qquad N=M+2,\qquad \eta=|u+v|.
\]

Assume the following bounds for a common $0<b\leq1$:

* Every neighboring squared spinor overlap in the reduced cyclic list obtained by removing $u,v$ is at least $b$. This includes $|\langle w|p\rangle|^2\geq b$ and the artificial overlap between the two ends of the physical window.
* The two actual exterior bonds $(A-1,A)$ and $(B,B+1)$ have squared spinor overlaps at least $b$.
* $M\eta/b^2\leq c$, for a sufficiently small absolute constant $c$.

Only the first assumption uses a cyclic list; its trace is an algebraic device. All time derivatives use the actual open chain in (1).

The [quantitative root theorem](quantitative-defect-root.md) gives one simple zero $q_*$ in a common disk $|q-1|<c_1b/M$. Put $s_*=q_*-1$ and

\[
K=4\frac{\langle w|v\rangle\langle v|u\rangle
\langle u|p\rangle}{\langle w|p\rangle}.
\tag{4}
\]

Its source-sensitive refinement is

\[
\boxed{
|s_*|\leq C|K|,\qquad
|2(1-q_*)-K|
\leq C\left(\frac{M|K|^2}{b}
+\frac{M\eta|K|}{b^{3/2}}\right).
}
\tag{5}
\]

Here and below constants are absolute apart from the displayed clock $\kappa$. The weaker bound $|K|\leq2\eta/\sqrt b$ remains available.

For clarity, (5) follows from the same normalized function $F(s)$ as in the root theorem. Its remainder obeys

\[
|F(s)-2s-K|\leq C\left[
\frac{M|s|^2}{b}+\frac{M\eta|s|}{b^{3/2}}
\right],\qquad
|F'(s_*)-2|\leq C\frac{M\eta}{b^{3/2}}.
\tag{6}
\]

Rouché on $|s|=C|K|$ first gives the improved location, and substitution then gives (5). The case $K=0$ follows directly from $F(0)=0$ and uniqueness. In particular $|F'(s_*)|\geq1$ after reducing $c$.

## Suppression by a regular buffer

Set $z=(q-1)/(q+1)$ and write a normalized buffer product as

\[
T_\ell(z)=(P_\ell+zQ_\ell)\cdots(P_1+zQ_1),
\qquad P_j=|n_j\rangle\langle n_j|,\quad Q_j=I-P_j.
\]

At $z=0$,

\[
T_\ell(0)=\alpha_\ell|n_\ell\rangle\langle n_1|,
\qquad
|\alpha_\ell|^2
=\prod_{j=1}^{\ell-1}|\langle n_{j+1}|n_j\rangle|^2
\geq b^{\ell-1}.
\tag{7}
\]

Changing $k$ projectors changes at most $2k$ internal overlap factors. The relative expansion therefore gives

\[
\|T_\ell(z)-T_\ell(0)\|
\leq |\alpha_\ell|\left[\left(1+\frac{|z|}{b}\right)^\ell-1\right].
\tag{8}
\]

When $\ell|z|/b$ is small, the top singular value $s_1(T_\ell)$ is comparable to $|\alpha_\ell|$. Since $\det(P_j+zQ_j)=z$, the other singular value satisfies the exact determinant identity and the bound

\[
\boxed{
\frac{s_2(T_\ell)}{s_1(T_\ell)}
=\frac{|z|^\ell}{s_1(T_\ell)^2}
\leq Cb\left(\frac{|z|}{b}\right)^\ell.
}
\tag{9}
\]

The top left and right singular lines are within $C\ell|z|/b$ of the lines of $n_\ell,n_1$. This follows directly from (8), by projecting a top singular-vector equation onto the orthogonal complement of the corresponding rank-one line. No random-product limit is involved.

At $q=q_*$, the hypothesis $M\eta/b^2\leq c$ makes these errors at most $c'\sqrt b$. Consequently the overlap of the outer top singular lines of the two buffers has modulus at least $\sqrt b/2$: their limiting overlap is precisely the artificial end-to-end overlap required above.

## Trace cancellation and marker drift

Normalize the full product by $(q+1)^N$ and split it as

\[
\mathcal P=T_R D T_L,
\qquad D=(P_v+zQ_v)(P_u+zQ_u).
\tag{10}
\]

Let $a_R,a_L$ be the top singular values of the buffers, and let $\delta_R,\delta_L$ be their singular-value ratios. Splitting each buffer into its leading rank-one term and its other singular term gives

\[
\mathcal P=a_Ra_L\chi|r\rangle\langle l|+E,
\qquad
\|E\|\leq C a_Ra_L\|D\|(\delta_L+\delta_R).
\tag{11}
\]

At the zero, $\operatorname{tr}\mathcal P=0$. Since $|\langle l|r\rangle|\geq\sqrt b/2$, this cancels the leading coefficient up to $E$ and proves

\[
\|\mathcal P(q_*)\|
\leq C b^{-1/2}a_Ra_L\|D\|(\delta_L+\delta_R).
\tag{12}
\]

The reduced rank-one cyclic trace is the product of the two internal buffer amplitudes and the two bridge overlaps. Its modulus is at least $b|\alpha_L\alpha_R|$. Equation (6) therefore gives

\[
|\partial_q\operatorname{tr}\mathcal P(q_*)|
\geq c b a_Ra_L.
\tag{13}
\]

Indeed the normalized scalar is $r_0F(s)/(q+1)^2$; the derivative of its prefactor drops out at a zero. Also $\|D\|\leq C(\eta+|s_*|)$, because $\|P_vP_u\|=\eta/2$.

The two exterior bond bounds imply

\[
\|C_{B+1}(q_*)\|+\|C_A(q_*)\|
\leq\frac{C\kappa}{|s_*|\sqrt b}.
\tag{14}
\]

Implicit differentiation of the simple zero in (3), followed by (9), (12), and (13), proves the open-window estimate

\[
\boxed{
|\dot q_*|
\leq\frac{C\kappa}{b}
\left(1+\frac{\eta}{|s_*|}\right)
\left[
\left(\frac{C|s_*|}{b}\right)^{\ell_L}
+\left(\frac{C|s_*|}{b}\right)^{\ell_R}
\right].
}
\tag{15}
\]

The formula with $s_*\ne0$ is enough for a nonzero retained momentum. A form without division by $s_*$ is useful when $\ell_L,\ell_R\geq m\geq1$ and $|s_*|\leq S$, $CS/b<1$:

\[
\boxed{
|\dot q_*|
\leq C\kappa\frac{\eta+S}{b^2}
\left(\frac{CS}{b}\right)^{m-1}.
}
\tag{16}
\]

For $m\geq2$ this tends to zero as $S\to0$, with $\eta$ fixed. The same inequality follows at a limiting zero by continuity of the polynomial evolution whenever the simple-root hypotheses persist.

These are instantaneous bounds for the actual trajectory. They do not compare its spin solution with a periodic solution and do not integrate a possibly large Lipschitz constant of the spin vector field.

## The adjacent crossover

In the notation of [the adjacent-gap calculation](adjacent-gap-transfer.md), let

\[
u+v=\sqrt\epsilon X,\qquad v+w=\sqrt\epsilon Y,
\qquad J=u+v+w,\qquad m=J/|J|,
\]

and put $H=|X||Y|$, $R=1+|X|+|Y|$. Suppose $\sqrt\epsilon R/\sqrt b$ is small. The left exterior spin is $p$, and the reduced bridge obeys $|\langle w|p\rangle|^2\geq b$. Then

\[
\boxed{
K=\epsilon\left[X\cdot Y-i\,m\cdot(X\times Y)\right]
+O\left(\epsilon^{3/2}HRb^{-1/2}\right).
}
\tag{17}
\]

To check the coefficient with an error uniform on asymmetric matching sections, first use the north spinor gauge about $m_0=-v$. If $X_T,Y_T$ are the tangent components in this plane, direct normalized spinors give exactly

\[
4\langle w|v\rangle\langle v|u\rangle
=\epsilon\frac{X_T\cdot Y_T-i\,m_0\cdot(X\times Y)}
{\sqrt{(1-\epsilon|X|^2/4)(1-\epsilon|Y|^2/4)}}.
\]

Here $X\cdot m_0=-\sqrt\epsilon|X|^2/2$, and similarly for $Y$. The difference between the displayed numerator and $X\cdot Y-i\,m_0\cdot(X\times Y)$ is therefore $O(\epsilon H^2)$. The denominator differs from one by $O(\epsilon R^2)$. The remaining ratio $\langle u|p\rangle/\langle w|p\rangle$ differs from one by $O(\sqrt\epsilon R/\sqrt b)$. Finally $|m-m_0|\leq C\sqrt\epsilon R$, so replacing $m_0$ by $m$ costs $O(\sqrt\epsilon HR)$. These estimates prove (17). Retaining the product $H$ rather than bounding it by $R^2$ is needed at a matching section where one tangent modulus is large and the other small.

For the displayed choice of defect pair, $\eta=\sqrt\epsilon|X|$ and $|K|\leq C\epsilon H$. Thus (5) identifies the normalized marker as

\[
\boxed{
\frac{2(1-q_*)}{\epsilon}
=X\cdot Y-i\,m\cdot(X\times Y)
+O\left(
\frac{\sqrt\epsilon HR}{\sqrt b}
+\frac{M\epsilon H^2}{b}
+\frac{M\sqrt\epsilon|X|H}{b^{3/2}}
\right).
}
\tag{18}
\]

One may instead distinguish the pair $v,w$. The same calculation has exterior ratio $\langle z|w\rangle/\langle z|u\rangle$, where $z$ is the next spin to the right, and gives the same leading $h-i\ell$. Choosing the smaller pair makes the last term in (18) at most $CM\sqrt\epsilon H^{3/2}/b^{3/2}$. Thus throughout a matching overlap with $H\leq\operatorname{poly}(n)$ and $R\leq\epsilon^{-\gamma}\operatorname{poly}(n)$, $0<\gamma<1/2$, the normalized identification error is $O(\epsilon^{1/2-\gamma}\operatorname{poly}(n))$.

This is the transmitted quantity $h-i\ell$ in the cylinder convention. The crude bound $O(M\eta^2/b^2)$ from the first root localization would be of order $\epsilon$ at the crossover center and would not prove this identification; the source-sensitive localization is essential.

## Polynomial shell consequence

Let $\epsilon=2^{-n}$ and $h_n=\epsilon n^A$. Consider a stopped segment of the actual trajectory on $[0,h_n]$ for which one fixed physical window has $M\leq n^D$ and $b\geq n^{-K_0}$. Suppose at every time some adjacent pair inside it obeys the reduced-window hypotheses, with

\[
\eta\leq\sqrt\epsilon n^{D_1},\qquad
\ell_L,\ell_R\geq m.
\tag{19}
\]

Assume only at the initial entry that $|q_*(0)-1|\leq S_0=\epsilon n^{D_2}$. The distinguished pair may change during a crossover. The scalar polynomial $\tau$ belongs to the fixed window, and the unique zero in its common disk is therefore the same continuous branch throughout. No error is added merely by changing which pair is used to identify it.

There is no need to assume continued smallness of $K$. Stop additionally at the first time $|q_*-1|=2S_0$. Equation (16), with $S=2S_0$, makes the total drift before $h_n$ smaller than $S_0/2$ for all sufficiently large $n$, so that extra stopping time cannot occur. Equation (6) then also gives $|K|\leq C|q_*-1|\leq C\epsilon n^{D_2}$ for whichever distinguished pair is used. Taking $S=2S_0$ in (16) proves

\[
\boxed{
\sup_{0\leq t\leq h_n}
\left|\frac{2[q_*(t)-q_*(0)]}{\epsilon}\right|
\leq C\epsilon^{m-1/2}n^{D_3},
}
\tag{20}
\]

for a finite exponent $D_3$ determined by the fixed polynomial cutoffs and $A$. Thus even a fixed number of regular buffer spins suffices for an error smaller than every inverse polynomial. A larger physical window is needed to keep the moving defect away from its ends, not to compensate for an exponential stability loss.

The artificial end-to-end overlap is also compatible with the stopping setup. If it is initially at least $2b$ and the actual bonds incident to the two endpoint spins remain at least $b$, then (1) bounds its total change over the horizon by $C\kappa h_n/\sqrt b$. For polynomial $b$ this is less than $b$ for all large $n$. Its regularity therefore follows from the same stopped physical-bond bounds and one initial skipped-pair condition.

The remaining use of (20) is geometric and probabilistic: the tracked defect must keep a regular reduced background, remain inside the window, and avoid a first bad-buffer crossing until the desired horizon. Initial flux control is available in [the initial-crossover estimate](initial-crossover-flux.md); the stationary flux of remote margin crossings is treated separately. This note supplies the missing open-boundary spectral estimate, not those persistence or first-return conclusions.
