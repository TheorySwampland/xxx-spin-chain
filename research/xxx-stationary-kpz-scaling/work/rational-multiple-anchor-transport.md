# Joint transport of multiple normal positive anchors

Date: 2026-11-15. Status: exact fixed-order analytic derivation, not independently reviewed. No simulation or numerical quadrature was performed. This extends [the complete one-deletion signed-product transport](rational-inherited-product-transport.md) to finitely many distinct normal positive anchors. The additional step is a joint source-contact divisibility argument for several one-gap prefixes. It does not estimate growing order or time, include exceptional short positive-anchor histories, or determine the stationary KPZ profile.

## Configuration and statement

Choose $j$ distinct parent trains, each of length at least three, and choose $j$ distinct shifted source labels for their positive anchors. After deleting the selected top row and shifted source from each train, let the distinguished physical prefixes have lengths $L_1,\ldots,L_j\geq2$ and tops $v_1,\ldots,v_j$. Their actual second-kernel meshes are

\[
X_\alpha=(v_\alpha-L_\alpha,v_\alpha-L_\alpha+1,\ldots,v_\alpha-1,v_\alpha+1,v_\alpha+2).
\tag{1}
\]

There are $k$ ordinary spectator trains of lengths $s_\beta\geq1$ and tops $V_\beta$. The remaining order and source lists are

\[
N=\sum_{\alpha=1}^jL_\alpha+\sum_{\beta=1}^ks_\beta,
\qquad q=(a,b),\qquad z=(a,1+b),\qquad \ell+r=N.
\tag{2}
\]

Let $\mathcal I_{L;s}^{(j)}(v,V;q)$ denote the complete density after the prescribed internal train residues, with both determinants, the actual second-kernel meshes, every scalar dressing and cross interaction, the physical phases and counting factor. A fixed normalization or source-independent accumulated anchor coefficient may be included throughout. No selected top phase is moved to a spectral node.

The complete inherited operation of an ordinary spectator is

\[
\boxed{
\mathcal T_\beta^{\rm old}(v;q)
=\int_{\Re V_\beta=1/2}^{\uparrow}\frac{dV_\beta}{2\pi i}
-\sum_{q_i\in q}\oint_{V_\beta=q_i-1}\frac{dV_\beta}{2\pi i}
-\sum_{\alpha=1}^j\oint_{V_\beta=v_\alpha-1}\frac{dV_\beta}{2\pi i}.
}
\tag{3}
\]

Every last-sum loop remembers one deleted shifted source. These are actual root cycles with their original labels and signs. They are not omitted when the corresponding source becomes a physical root.

Use distinct original source radii below $\epsilon$, with $\max|b|<\min|a|$. Each promoted root initially has its deleted-source circle $C_{\rho_\alpha}$, below every remaining unshifted-source radius. Choose

\[
\epsilon<c<d<\tfrac12.
\tag{4}
\]

Then the complete source-integrated signed product satisfies

\[
\boxed{
\oint_q\oint_{\prod_\alpha C_{\rho_\alpha}}
\left[\prod_{\beta=1}^k\mathcal T_\beta^{\rm old}(v;q)\right]
\mathcal I_{L;s}^{(j)}\prod_{\alpha=1}^j\frac{dv_\alpha}{2\pi i}
=
\oint_q\oint_{C_c^j}
\left[\prod_{\beta=1}^k\mathcal T_\beta^{\rm old}(v;q)\right]
\mathcal I_{L;s}^{(j)}\prod_{\alpha=1}^j\frac{dv_\alpha}{2\pi i}.
}
\tag{5}
\]

On the right, first use distinct compact radii between $\epsilon$ and $d$. The common-radius expression is the continuation of the complete grouped operation described below. It does not define individual colliding marker loops by an arbitrary choice of residue order.

Equation (5) holds for every fixed train composition, integer generating separation, counting parameter near one and finite complex time. It commutes with the complete counting Hessian, spatial difference and exact time subtraction. The vertical integrations retain the established finite grouped cutoff and delayed-anchor prescription. No bound uniform in $N,j$ or time is asserted.

## Distinct-source deletion

The local input is the [complete shifted-source deletion](rational-shifted-source-anchor.md), iterated on the generic locus of distinct selected source coordinates. If the selected parent tops are $U_\alpha$ and their selected shifted sources are $b_\alpha$, use

\[
\eta_\alpha=U_\alpha-b_\alpha-1.
\tag{6}
\]

Choose the anchor-loop radii below the separations of the distinct source circles. The selected axes are normal there. Potential bare train join planes are separated; canceled physical overlap or common-top divisors do not reappear merely because their coordinates also satisfy source equations. If an ordinary spectator carries the old negative anchor of the same selected source, parent length at least three is precisely the normal case proved in [the joint source-anchor theorem](rational-joint-source-anchor.md). The length-two join-plane exception from that theorem is excluded here.

The first determinant is unchanged by an earlier decoration. Its exact deletion law therefore applies to each subsequent selected train, retaining every other train and source. In the second determinant, existing decorated-prefix rows are finite in the current anchor coordinate at generic distinct selected sources. The only singular entries of the selected source column are the current ordinary train's three local rows at $b_\alpha-1,b_\alpha,b_\alpha+1$. Their cofactor contraction changes only this train to the stencil (1). All previously created stencils persist after column deletion. The exact source-dressing ratio cancels as in the single-anchor proof.

Consequently the complete unnormalized local residue contributes $-1$ at each deletion. With the normalization $1/[2^n(n!)^2]$ at parent order $n$, the $j$ selected local residues have coefficient

\[
(-1)^j\frac{(n-j)!^2}{2^j n!^2}
\tag{7}
\]

relative to the normalized order-$(n-j)$ decorated density. A subsequent chamber-crossing sign, selected-source multiplicity or train-label multiplicity is external to (7). The phase of each removed physical row cancels exactly against its own original shifted-source phase, and $db_\alpha$ becomes $dv_\alpha$ on the inherited circle.

This is an identity of the complete meromorphic density first proved on the separated generic locus, hence continued with the prescribed original contours. It does not assume that individual kernels have commuting residues at a non-normal intersection. Two selected ordinary positive trains assigned to the same shifted source have zero joint normal residue by the known same-source exclusion. Thus the distinct-source restriction is compatible with the normal selected-occurrence sum; it does not cover a singleton's higher positive pole.

Taking the positive residues in the complete ordinary spectator product produces exactly (3). Every old negative-source marker is retained, including markers referencing other selected sources. No expansion of that product into isolated marker blocks is needed for the transport proof.

## Inverse chamber with several fixed prefixes

Give each current ordinary block a tag $T$ or $C$, meaning respectively (3) or a compact root integral on $C_d$. All distinguished prefixes retain their top, one-gap mesh and length at least two. Select one ordinary $T$ block $\beta$. Its exact inverse chamber identity is

\[
\boxed{
\mathcal T_\beta^{\rm old}\mathcal I_{\mathcal P}^{(j)}
=\mathcal C_\beta\mathcal I_{\mathcal P}^{(j)}
-\sum_{\substack{\gamma\ne\beta\\\gamma\text{ ordinary}}}
\mathcal I_{\mathcal P\downarrow(\beta,\gamma)}^{(j)}
-\sum_{\alpha=1}^j
\mathcal I_{\mathcal P\downarrow(\beta,\alpha)}^{(j)}.
}
\tag{8}
\]

The selected ordinary block is appended below the target; its root operation disappears and the target retains its old tag. Appending below a distinguished prefix increases $L_\alpha$ by $s_\beta$, keeps its top $v_\alpha$, and preserves its $h=1$ mesh with coefficient one. This is the exact attachment coefficient in [the decorated collision theorem](rational-decorated-train-collision.md). Total physical order, sources and normalization stay fixed.

To prove (8), expand the other $T$ operations into their prescribed free and old-anchor cycles while keeping the loops unpinned. Deform the selected ordinary root from its compact circle to the common upward line. For every distinguished prefix, the additional left divisors are

\[
V_\beta=v_\alpha-1,
\qquad V_\beta=v_\alpha-L_\alpha.
\tag{9}
\]

The first is exactly its inherited marker in (3), possibly removable for coincident bottoms. The second is the lower attachment, whose complete residue is minus the merged density. They are distinct since $L_\alpha\geq2$. The upper attachment $V_\beta=v_\alpha+s_\beta$ lies to the right of the common line. The ordinary/decorated collision classification supplies no other overlap pole for $h=1$.

The same chamber inequalities hold for every other spectator tag. A free spectator has lower attachment at real part at most $-1/2$ and upper attachment at least $3/2$. A compact spectator has its lower attachment outside the compact circle to the left and its upper attachment to the right of the line. For a spectator on an old source loop near $q_i-1$, the selected singleton's upper attachment near $q_i$ lies inside its compact circle. For a spectator on a deleted-source marker near $v_\alpha-1$, that upper attachment lies near $v_\alpha$ and is also strictly inside, because every promoted root lies inside $C_d$. Longer selected blocks have their upper attachments to the right. All lower attachments stay outside on the left. Anchor-loop radii are chosen below these fixed margins and the distinct marker-center separations before any pinning.

The selected moving ordinary block has the same one-center decay as in the ordinary chamber. With previous cutoffs fixed its closing arc vanishes, and Cauchy's theorem gives (8). This argument retains every marker term, including mixed intersections among them. It neither discards the old loops individually nor promotes a partial marker product to a complete one.

Iterate (8) by any deterministic choice of the current $T$ block. Each branch removes exactly one $T$ tag, either by changing it to $C$ or by merging that root into another block. After at most $k$ replacements, the result is a finite signed sum of compact terminal terms

\[
\left[\prod_{\gamma}\oint_{C_d}\frac{dV_\gamma}{2\pi i}\right]
\mathcal I_{L';s'}^{(j)}(v,V;q),
\qquad L'_\alpha\geq L_\alpha\geq2.
\tag{10}
\]

A history with $h$ lower mergers has sign $(-1)^h$. Every actual history multiplicity is retained. There is no collision or merger between two distinguished prefixes in this recursion: only ordinary blocks are selected and appended below their targets.

## Joint rational factorization

Fix a terminal term (10), initially with generic ordinary points on $C_d$. Put

\[
A(x)=\prod_i(x-a_i),\quad B(x)=\prod_i(x-b_i),\quad
Q(x)=A(x)B(x-1),\quad
\mathscr S_{\ell,r}=\frac{\Delta(z)\Delta(q)}{\mathcal D(a,b)}.
\tag{11}
\]

Strip off the physical phase

\[
\Phi=\frac{\prod_{w\text{ physical}}b_{m,t}(w)}{\prod_{z_i}b_{m,t}(z_i)}.
\tag{12}
\]

On the domain $|a_i|,|b_i|<\epsilon$ and $|v_\alpha|<c$, there is a factorization

\[
\boxed{
\mathcal I_{L';s'}^{(j)}
=\mathscr S_{\ell,r}\,\Phi
\prod_{\alpha=1}^j\frac{B(v_\alpha)}{Q(v_\alpha)}
\prod_{\alpha<\beta}(v_\alpha-v_\beta)^{e_{\alpha\beta}}
\widetilde H(v,V;a,b;\kappa),
\qquad
e_{\alpha\beta}=1+\mathbf1_{L'_\alpha=L'_\beta},
}
\tag{13}
\]

where $\widetilde H$ is jointly holomorphic in every small-disk root and source variable. It includes every remaining rational factor and the full counting dependence. Ordinary compact diagonals are interpreted by the complete density's removable continuation. The physical phase itself is not asserted holomorphic at a promoted root's origin.

First extract the source alternants and the displayed endpoint factors. The [compressed first determinant](rational-multitrain-first-determinant.md) has only its explicit endpoint denominators in the source variables. Since every $L'_\alpha\geq2$, its distinguished lower endpoint is shifted by at least one from the small disk. Multiplying by $\prod_\alpha Q(v_\alpha)$ clears all its remaining small-disk source denominators after division by $\Delta(z)$. Ordinary endpoint factors stay away from that disk because their tops are on $C_d$; a singleton's apparent double endpoint is harmless there. Interpolation expressions can have root-difference denominators, but no additional source denominator.

For the second determinant, use the original Cauchy mesh matrix, not an isolated moment quotient. Every node of (1) is $v_\alpha+k$ with a nonzero integer $k$, so its Cauchy entries are jointly holomorphic in the small source/root domain. Every ordinary node is $V_\gamma+k$, also outside the source disk. Source-column alternation therefore gives a jointly holomorphic quotient by $\Delta(q)$. The actual scalar dressing contains the explicit factor $B(v_\alpha)$ from each physical top; no mesh node at $v_\alpha$ can cancel it. This proves extraction of all factors outside the root-difference product in (13).

Any remaining root divisor is a physical integer-shift divisor. Nonzero shifts between two promoted roots are excluded by $2c<1$. For a compact ordinary root, $|V_\gamma+k|\geq1-d>c$ when $k\ne0$, while $|V_\gamma|=d>c$. Thus only promoted-root diagonals $v_\alpha=v_\beta$ need examination.

At such a diagonal set $m=\min(L'_\alpha,L'_\beta)$. The physical first-determinant pair factor has pole order

\[
m-e_{\alpha\beta}.
\tag{14}
\]

The two meshes share the $m$ consecutive nodes below their common top and both nodes one and two units above it, for exactly $m+2$ shared nodes. Their second determinant therefore has a zero of order at least $m$, by the spectral rowspace confluence theorem. Consequently the complete rational factor has a zero of order at least $e_{\alpha\beta}$.

These generic pair calculations prove polynomial divisibility, not merely separate pointwise removability. Clear all explicit rational denominators in a common numerator. Each linear factor $v_\alpha-v_\beta$ divides that numerator to the order needed to cancel its denominator and leave the indicated zero. Distinct pair factors are irreducible and relatively prime as polynomial factors; their product consequently divides the same numerator. The resulting identity continues in all source variables. This proves joint holomorphy and (13) at every multiple root/source intersection, including several $v_\alpha=a_i$ at once. A canceled divisor cannot return at its intersection with a source plane.

For ordinary compact coincidences, the usual ordinary pair alternants remove the apparent row poles with all distinguished meshes retained as spectator rows. The same divisibility argument continues through multiple ordinary coincidences. One can first use distinct exterior compact radii and then pass to the common $C_d$.

## Complete source contact

Fix a promoted root $v_\alpha$ and one unshifted source $a=a_i$. Away from other intersections the only source pole of this root inside the small disk is the simple contact $v_\alpha=a$. There is no pole at a remaining shifted source: the actual second dressing contributes $B(v_\alpha)$ and the first determinant is regular there.

The displayed source factor in its residue obeys the exact identity

\[
\boxed{
\mathscr S_{\ell,r}(a,b)\frac{B(a)}{A'(a)B(a-1)}
=-\mathscr S_{\ell-1,r}(a^-,b)
\prod_{a_h\in a^-}\frac{a-a_h}{1-(a-a_h)^2}.
}
\tag{15}
\]

Thus all mixed source denominators involving $a$ and all same-family source coincidences are removed. This is the same complete source identity as in [compact spectator transport](rational-compact-spectator-transport.md); no source factor has been dropped.

The remaining issue is the other promoted roots, which can lie inside this source circle. For every $\beta\ne\alpha$,

\[
A(v_\beta)=(v_\beta-a)A^-(v_\beta).
\tag{16}
\]

The pair factor in (13), evaluated at $v_\alpha=a$, contains at least one factor $a-v_\beta$, up to a fixed sign determined by the ordering of the pair. It cancels (16) exactly. The extra factor for equal lengths remains a zero. After this cancellation, no denominator depending on $a$ remains at $a=v_\beta$. The holomorphic $\widetilde H$ supplies no additional source or root-intersection denominator. Because (13) is a joint factorization, all such cancellations hold simultaneously when several promoted roots coincide with $a$; there is no extra diagonal residue.

At the contact the selected physical top phase cancels the original source phase $b_{m,t}(a)$. Its remaining rows are

\[
a-L'_\alpha+1,\ldots,a-1.
\tag{17}
\]

Their combined spatial ratio is $(a-1)/(a-L'_\alpha)$ and their energy is $(L'_\alpha-1)/[2(a-L'_\alpha)(a-1)]$. Both, and the inverse spatial ratio, are holomorphic in the small source disk. Every other physical phase is independent of $a$. Hence for fixed generic other source/root coordinates on their cycles, the complete contact is holomorphic in $a$ throughout its disk, including $a=0$, every remaining source coordinate, and every other promoted root inside the disk. Therefore

\[
\boxed{
\oint_{a_i}\operatorname*{Res}_{v_\alpha=a_i}
\mathcal I_{L';s'}^{(j)}\,\frac{da_i}{2\pi i}=0.
}
\tag{18}
\]

Only the contact variable's origin singularity has canceled here. Other promoted roots retain their physical essential points at zero and remain integrated on their own circles. No joint phase holomorphy at all root origins is used.

## Transport and canonicalization

Transport the roots of a compact terminal term one at a time, first to mutually distinct radii $c_\alpha$ with $\epsilon<c_\alpha<d$. Every nonzero root shift stays outside the deformation disk. A common-top diagonal is holomorphic by (13), even before source integration. The only crossed divisors are the contacts in (18), each of which vanishes after integration in its own unshifted source. The promoted origin remains inside both contours, while all its other physical phase singularities stay outside.

All terminal contours are compact. Their separated starting cycles permit Fubini, and the contact cancellation extends through the otherwise non-normal simultaneous source/root intersections by (13). Sequential one-root transport therefore proves joint transport of every term (10), irrespective of whether another promoted root is still on an inherited small circle or has already moved outside the source band.

On the compact terminal side, every mutual promoted-root diagonal has the zero displayed in (13). The distinct $c_\alpha$ can consequently be set to the common radius $c$. The same finite inverse expansion (8) applies before and after transport. Summing the transported compact terminal terms proves (5).

This procedure also specifies the complete grouped operation at a collision of deleted-source marker centers. Prove (8) with all promoted roots distinct and all marker loops retained, use its finite compact expression (10), and then continue that whole expression. At a limiting coincidence, separate marker residues may have intersecting or higher-order local planes. Their contribution is the limit of the complete identity, with their original signs and multiplicities. No individual marker is set to zero and no arbitrary exchange of non-normal residues is imposed.

After this regrouping, the initial radial ranks of the deleted shifted sources no longer occur. All promoted roots lie outside both source bands, and all ordinary roots lie farther out. Same-family source coincidences are removable by the two retained source alternants and the absence of unshifted same-family scalar denominators. Their surviving radii can be changed to canonical family cycles while retaining $\max|b|<\min|a|$ and the same source-origin essential points. Distinct deleted-source assignments or ranks therefore give the same canonical complete value when their remaining labels and distinguished prefix data agree.

## Scope

The theorem supplies the analytic input for a multiple marked-occurrence telescope: $j$ separately selected normal positive anchors leave $j$ one-gap prefixes, their entire inherited ordinary signed product transports, and their deleted-source ranks can be canonicalized. It proves this before a counting specialization and therefore for the complete physical mark and static subtraction.

It does not replace (3) by an operation omitting the deleted-source markers. It does not apply to a partially selected marker product, an unproved first-anchor selection, a decoration with a longer top gap, or exceptional positive anchors whose parent length is one or two. No full nonempty-anchor family, fugacity reconstruction, growing-order bound or long-time KPZ profile follows without the corresponding additional argument.
