# Rational joint source anchor

Date: 2026-11-15. Status: exact local residue and marked-source deletion identity, not independently reviewed. No simulation or quadrature was performed. The identities retain the complete counting field, physical source, coefficient normalization and inherited source contour. They do not assert that an individual double-anchor block vanishes after source integration.

The new overlap pole in [the decorated collision theorem](rational-decorated-train-collision.md) is the old negative anchor of the source deleted by the preceding positive anchor. For a parent positive train of length at least three, these two operations commute as residues of the complete bare density. Their common value is generally nonzero. They represent the same double-anchor block in two orders, rather than a pair of terms with opposite signs.

There is also a useful history selection: two ordinary trains cannot both take old negative anchors at the same source. After one positive deletion, at most one surviving spectator therefore retains an old-anchor reference to the deleted source. This gives the explicit signed-cycle recursion below. A length-two parent is exceptional: a genuine train-join plane passes through the joint anchor, and its residue is exactly the defect in exchanging the two anchor orders.

## Parent coordinate and local divisor

Fix a remaining generic source configuration and select one shifted source $b$, whose original first-determinant position is $z_*=b+1$. Let the two selected bare trains have lengths $S=L+1$ and $t$, with tops $U,V$. All their internal train residues have already been taken, as in the [vertical chamber](rational-vertical-chamber.md). Let $F_n(U,V;b)$ denote the complete normalized order-$n$ generating density on this train partition, with any generic spectator train present.

For the main result assume $L\geq2$, and introduce

\[
\alpha=U-b-1,\qquad \beta=V-b+1.
\tag{1}
\]

The full density has simple generic source poles at $\alpha=0$ and $\beta=0$. At their intersection the two physical train tops differ by two. Since $S\geq3$, this is a physical overlap, not an endpoint attachment. The bare complete train-pair theorem removes the entire divisor $\alpha-\beta=0$.

That removal remains valid at the source intersection. The densities are rational in these root coordinates times a locally holomorphic physical phase. Cancellation of an irreducible row denominator holds identically in the source variables; its intersection with a source plane does not restore the canceled denominator. With $b$ fixed generically away from a bare essential point, and every other source/root divisor separated, the local form is consequently

\[
\boxed{F_n(\alpha,\beta;b)=\frac{N(\alpha,\beta;b)}{\alpha\beta},
\qquad N\text{ jointly holomorphic}.}
\tag{2}
\]

No claim of holomorphy at $b=0$ is used. The source itself remains on its prescribed small circle. In particular, the physical essential singularity in that source variable is retained.

Residues here mean coefficients of the inverse local coordinate, equivalently integrals over positive small circles. Equation (2) gives the source-preserving order exchange

\[
\boxed{
\mathcal D_{A,B;b}:=
\operatorname*{Res}_{\beta=0}\operatorname*{Res}_{\alpha=0}F_n
=\operatorname*{Res}_{\alpha=0}\operatorname*{Res}_{\beta=0}F_n
=N(0,0;b).
}
\tag{3}
\]

Thus either nesting of the two small circles gives the same value. This assertion applies to the complete density, not separately to its two determinants, whose row-overlap poles and zeros need not commute before multiplication.

## Exact relation to the decorated overlap

The [positive-anchor deletion theorem](rational-shifted-source-anchor.md) states, for the chosen labelled source and train,

\[
\operatorname*{Res}_{\alpha=0}F_n
=-\frac1{2n^2}I_{n-1}^{\mathrm{dec}}(v=b,V;q'),
\tag{4}
\]

where $q'$ omits the selected source $b$. The selected physical train now has length $L$, top $v=b$, and one top-gap decoration. Every spectator remains ordinary. The removed row/source phases cancel, its source prefactors cancel by the exact anchor ratio, and $db/(2\pi i)$ becomes the shortened-root differential $dv/(2\pi i)$.

Its old negative-anchor circle is not deleted with its source label. It becomes

\[
V=v-1+\beta,
\qquad |\beta|=\eta.
\tag{5}
\]

Therefore (3) and (4) give

\[
\boxed{
\mathcal D_{A,B;b}
=-\frac1{2n^2}
\operatorname*{Res}_{V=b-1}I_{n-1}^{\mathrm{dec}}(b,V;q').
}
\tag{6}
\]

If $\mathcal R_{L,t}(V;q')$ denotes the decorated overlap residue taken in its moving top, namely

\[
\mathcal R_{L,t}(V;q')=
\operatorname*{Res}_{v=V+1}I_{n-1}^{\mathrm{dec}}(v,V;q'),
\]

then the coordinate $v-V-1$ equals $-\beta$ after $v=b$. Hence

\[
\boxed{
\mathcal D_{A,B;b}=\frac1{2n^2}
\mathcal R_{L,t}(b-1;q').
}
\tag{7}
\]

The sign in (7) is the root-coordinate sign, not a contour-crossing sign. All scalar source factors of the decorated residue in the collision theorem are present. There is no extra source-sector multiplicity, row-label factor or anchor fugacity in (6)–(7).

The physical phase after deletion is

\[
B_L(b)B_t(b-1)
\prod_{\mathrm{other\ train}} B_{s_\gamma}(v_\gamma)
\bigg/\prod_{z\ne b+1}b_{m,t}(z).
\tag{8}
\]

In particular, its $B_L(b)$ factor still has an essential point at $b=0$. The double-anchor source integral cannot be declared zero from phase cancellation of the removed top alone.

## Actual old-anchor cofactor

The old-first calculation gives a direct source-preserving formula for the same block. Write

\[
N_0(x)=A(x-1)B_-(x),\qquad
c_n=\frac{(-1)^{\ell r}}{\mathcal D_n(a,b)},
\]

where $B_-$ removes the selected shifted source and $\mathcal D_n$ is the full original source denominator. Place the selected source column last, and let $j_*$ be the row index of the spectator top $w_*=b-1$. The dressed second determinant has rows

\[
\left((w-b)N_0(w)G(w),\quad
\frac{N_0(w)}{(w-b)^2-1}\right),
\qquad G(w)=(g(w-q'_a))_a.
\]

Only its selected column at $w_*$ is singular in $\beta$. Its exact residue is

\[
\boxed{
\operatorname*{Res}_{\beta=0}\mathcal U_n
=c_n(-1)^{j_*+n}
\left[-\frac{N_0(b-1)}2\right]
\prod_{w\ne w_*}(w-b)N_0(w)
\det[g(w-q'_a)]_{w\ne w_*,a}.
}
\tag{9}
\]

The selected positive train is still at top $b+1+\alpha$ in (9). To obtain $\operatorname{Res}_\beta F_n$, multiply (9) by

\[
\frac{\kappa^{m-\ell}}{2^n(n!)^2}
\frac{\prod_w b_{m,t}(w)}{\prod_z b_{m,t}(z)}
\left(\operatorname*{Res}_{\mathcal T}\det M_\kappa\right),
\tag{10}
\]

evaluated at $V=b-1$. This keeps the complete first determinant and every source factor. The old pole does not remove a first-determinant source, and (9) must not be replaced by an ordinary lower-order coefficient.

This also explains why the shared source column does not force the double anchor to vanish. Set

\[
m=\min(L-1,t),\qquad e=\mathbf1_{t=L-1}.
\]

At $\beta=0$, the physical first determinant has $m-e$ overlap powers and one positive-source pole, for total generic order $\alpha^{-(m-e+1)}$. After the old top row is deleted in (9), its ordinary $g$ determinant has $m-1$ coincident row pairs and therefore vanishes to order $m-1$. The scalar row factor at $w=b+\alpha$ supplies one further power of $\alpha$. Thus

\[
\operatorname*{Res}_{\beta=0}F_n=O(\alpha^{e-1}).
\tag{11}
\]

The orders are sharp for generic sources as identities in the counting parameter, by the confluent-row independence used in the decorated collision theorem. It follows that

\[
\boxed{\mathcal D_{A,B;b}\text{ is generically nonzero if }t\ne L-1,
\quad\mathcal D_{A,B;b}=0\text{ if }t=L-1.}
\tag{12}
\]

The exceptional equality is exactly coincidence of the two physical bottoms. Particular counting/spin specializations can impose additional zeros, but no universal pointwise annihilation follows from the shared source column.

For the explicit decorated length-three/singleton example of the collision theorem, the parent lengths are four and one. Equation (7) multiplies its complete reduced overlap coefficient $1/48$ by $1/(2n^2)$. With no other train, $n=5$, so the parent double-anchor coefficient is $1/2400$ times the full reduced physical scalar and the stated confluent determinant factors.

## Same-source exclusion

Let two ordinary trains take old negative anchors at the same common source $q$, with tops

\[
V_i=q-1+\beta_i,\qquad i=1,2.
\]

Keep all other roots generic. Their bare complete density has no row-difference pole at $\beta_1=\beta_2$, and each negative-source pole is simple. Thus $\beta_1\beta_2F$ is holomorphic locally. The ordinary train-pair numerator has a zero when the two upper endpoints coincide; for equal lengths it has a double zero. Consequently

\[
\beta_1\beta_2F=(\beta_1-\beta_2)H(\beta_1,\beta_2)
\]

for a holomorphic $H$, with an additional vanishing factor when the lengths agree. Therefore

\[
\boxed{
\operatorname*{Res}_{\beta_1=0}
\operatorname*{Res}_{\beta_2=0}F=0.
}
\tag{13}
\]

This is a meromorphic identity in every remaining root and source. Later residues preserve it when taken in that order. With a positive parent of length at least three, the joint axes are normal as in (2), so (13) also holds after commuting that positive residue first. Thus a deleted source can leave at most one surviving old-anchor spectator.

The same proof excludes two simple positive anchors at the same shifted source when their bare train lengths are at least two: their upper endpoints again coincide, while both generic source poles are simple. No statement about a singleton's double positive pole is needed here.

## Marked-source deletion recursion

Fix the positive train $A$ of parent length at least three. For an ordinary spectator $B$, define the remaining-source signed operation

\[
T_B(q')=\mathcal V_B-\sum_{q_j\in q'}\mathcal A^-_{B,q_j},
\qquad
M_B(v)=\mathcal A^-_{B,v},
\tag{14}
\]

where $\mathcal V_B$ is the common-line integral and $M_B(v)$ is the positive loop at $V_B=v-1$. Its center moves with the promoted root, precisely as in (5). The original spectator operation is $T_B(q')-\mathcal A^-_{B,b}$.

Apply the positive anchor locally with the same prescribed root/source contours. Its source deletion gives

\[
\begin{aligned}
&\mathcal A^+_{A,b}
\left[\prod_{B\ne A}\left(T_B(q')-\mathcal A^-_{B,b}\right)F_n\right]\\
&\qquad=-\frac1{2n^2}
\left[\prod_{B\ne A}\left(T_B(q')-M_B(v)\right)
I_{n-1}^{\mathrm{dec}}\right].
\end{aligned}
\tag{15}
\]

The equality keeps $db$ as $dv$ and all source-circle radial ranks. On the fixed-order cycles covered by [absolute integrability](rational-chamber-absolute-integrability.md), the common-line integrations can be interchanged with the local anchor operation. Compact anchor cycles retain their stated nesting.

All terms with at least two $M$ factors vanish by (13). Consequently (15) reduces exactly to

\[
\boxed{
-\frac1{2n^2}
\left[
\prod_{B\ne A}T_B(q')
-\sum_{B\ne A}M_B(v)
\prod_{C\ne A,B}T_C(q')
\right]I_{n-1}^{\mathrm{dec}}.
}
\tag{16}
\]

This is an old-history recursion with the source marker retained. The second term is the genuine double-anchor sector (6), not a negligible error. The external minus sign from crossing the positive anchor in the vertical chamber changes the overall prefactor of (16) to $+1/(2n^2)$. History selectors and sector multiplicities, when applied to the full nonempty-anchor family, remain those in the separate [history theorem](rational-anchor-history-multiplicity.md).

For two selected roots alone, expanding the two signed contour differences gives a mixed corner with crossing sign $(-1)(-1)=+1$. Reversing the order of the two deformations produces the same mixed corner by (3). It does not produce an opposite-sign partner. Differences between contour paths cancel only after the full corresponding boundary identity is assembled; equality of the two local residue orders is not a proof that their common double-anchor term vanishes.

## Length-two parent and the join plane

For a positive parent of length $S=2$, the shortened train is a singleton. Now $U-V=2$ is a true endpoint attachment. In the coordinates (1), the additional divisor is

\[
\delta=\alpha-\beta=0.
\]

All three local planes must remain. The complete density has the form

\[
F_n=\frac{N(\alpha,\beta)}{\alpha\beta(\alpha-\beta)}
\]

with holomorphic $N$, allowing zeros in the numerator. Direct coefficient extraction gives

\[
\boxed{
\operatorname*{Res}_{\beta}\operatorname*{Res}_{\alpha}F_n
-\operatorname*{Res}_{\alpha}\operatorname*{Res}_{\beta}F_n
=-\operatorname*{Res}_{\beta}\operatorname*{Res}_{\delta}F_n.
}
\tag{17}
\]

For example, the left side is $-\partial_\beta N(0,0)-\partial_\alpha N(0,0)$, while the last iterated residue is $(\partial_\alpha+\partial_\beta)N(0,0)$. This calculation retains the moving plane; it does not replace it by an axis.

The $\delta$ residue appends the length-two train above the ordinary length-$t$ train with positive orientation. It is the complete merged length-$(t+2)$ density. Its top is $b+1+\beta$, so the final $\beta$ residue is the merged train's positive anchor. Using the normalized deletion theorem,

\[
\boxed{
\operatorname*{Res}_{\beta}\operatorname*{Res}_{\alpha}F_n
-\operatorname*{Res}_{\alpha}\operatorname*{Res}_{\beta}F_n
=\frac1{2n^2}I_{n-1}^{\mathrm{merged,dec}}.
}
\tag{18}
\]

The merged decorated train has length $t+1$, top $b$, and the inherited source circle. Any spectator and every physical source factor remain present. Thus the pair-boundary case has a concrete additional channel; it cannot use the normal-axis commutation (3).

## Physical source and scope

The counting Hessian, complete centered spatial difference and exact time-zero subtraction commute with (3), (6), (9), (13), (16) and (18). They act on the whole density, including its counting prefactor and every physical phase. The double-anchor block can acquire a special marked zero, but the residue algebra supplies no general spin cancellation.

The theorem identifies the decorated overlap with its precise parent source history and reduces one deleted-source marker to zero or one old-anchor spectator. It also records the only local extra train-join plane in this positive/negative same-source geometry. It leaves the remaining joint contour deformation and full integrated cancellation to a contour theorem that carries the moving marker cycle. Treating that cycle as a fixed spectator contour would change (15) and lose the block in (6).
