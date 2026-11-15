# Transport of the complete deleted-source signed product

Date: 2026-11-15. Status: analytic fixed-order theorem, not independently reviewed. This extends the two-train joint identity to an arbitrary finite collection of ordinary spectators. It transports the entire inherited signed product while retaining the old reference to the deleted source. It does not replace that product by the remaining-source product with the reference omitted.

The [joint anchor theorem](rational-joint-source-anchor.md) identifies the deleted-source overlap and its signs. The [two-train cycle identity](rational-deleted-reference-cycle.md) is the first case of the inverse recursion below, and [compact spectator transport](rational-compact-spectator-transport.md) supplies its terminal source cancellation.

## Configuration and theorem

After exactly one positive shifted-source deletion, let one distinguished train have physical length $L\geq2$, top $v$, and second-kernel top gap $h=1$. Let $k\geq0$ other trains be ordinary, with lengths $s_1,\ldots,s_k$ and tops $V_1,\ldots,V_k$. No other positive anchor or decoration has been applied. The remaining source lists are $q=(a,b)$ and $z=(a,1+b)$, and the remaining order is $N=L+\sum_\beta s_\beta$.

Write $\mathcal I_{L;s}^{\rm dec}(v,V;q)$ for the complete normalized physical density after its prescribed internal-train residues. It includes the unchanged first determinant, actual decorated second kernel, scalar dressing, full counting dependence, physical phases and all cross-train factors. A source-independent scalar from the selected positive-anchor occurrence may be included throughout.

For each ordinary spectator define the inherited operation

\[
\mathcal T_\beta^{\rm old}(v;q)
=\int_{\Re V_\beta=1/2}^{\uparrow}\frac{dV_\beta}{2\pi i}
-\sum_{q_j\in q}\oint_{V_\beta=q_j-1}\frac{dV_\beta}{2\pi i}
-\oint_{V_\beta=v-1}\frac{dV_\beta}{2\pi i}.
\tag{1}
\]

The final loop remembers the shifted source deleted from the positive anchor. It is an actual spectator root loop; it must not be removed because its old source coordinate is now the physical root $v$.

Take all source radii below $\epsilon$, an inherited promoted-root circle $C_\rho$ below every unshifted source radius, and an ordinary promoted-root circle $C_c$ with

\[
\epsilon<c<d<\frac12.
\tag{2}
\]

The larger compact radius $d$ is used only for intermediate spectator contours. Distinct source radii and sufficiently small anchor-loop radii are retained. Then

\[
\boxed{
\oint_q\oint_{C_\rho}\frac{dv}{2\pi i}
\left[\prod_{\beta=1}^k\mathcal T_\beta^{\rm old}(v;q)\right]
\mathcal I_{L;s}^{\rm dec}
=
\oint_q\oint_{C_c}\frac{dv}{2\pi i}
\left[\prod_{\beta=1}^k\mathcal T_\beta^{\rm old}(v;q)\right]
\mathcal I_{L;s}^{\rm dec}.
}
\tag{3}
\]

The equality holds for every fixed train composition, integer generating separation, counting parameter near one, and finite complex time. It also holds after the complete counting Hessian, spatial difference and exact time subtraction. The spectator operations keep their finite grouped contour prescription; fixed-order absolute integrability can be used wherever its hypotheses have been established. No bound uniform in order or time is claimed.

## Inverse chamber replacement

Allow each current ordinary block to have a tag $T$ or $C$. A $T$ tag means the complete operation (1); a $C$ tag means its top is integrated on $C_d$. The distinguished decorated block retains top $v$, the same gap $h=1$, and length at least two.

Choose one ordinary block $\alpha$ with a $T$ tag. With all other operations retained, its exact inverse chamber identity is

\[
\boxed{
\mathcal T_\alpha^{\rm old}\mathcal I_{\mathcal P}^{\rm dec}
=\mathcal C_\alpha\mathcal I_{\mathcal P}^{\rm dec}
-\sum_{\substack{\beta\ne\alpha\\\beta\text{ ordinary}}}
\mathcal I_{\mathcal P\downarrow(\alpha,\beta)}^{\rm dec}
-\mathcal I_{\mathcal P\downarrow(\alpha,0)}^{\rm dec}.
}
\tag{4}
\]

Here $0$ labels the distinguished decorated block. In a merge, block $\alpha$ is appended below the target block, its root operation disappears, and the target root retains its existing tag. For an ordinary target, the merged block stays ordinary. For target $0$, the distinguished train length increases by $s_\alpha$, its physical top remains $v$, and its spectral mesh retains $h=1$ with coefficient one. Every merged density keeps the same total remaining order, source lists and occupation/factorial normalization.

To prove (4), expand the other $T$ operations into their prescribed free and old-anchor cycles, keeping these loops unpinned. Deform the selected ordinary top from $C_d$ to the common upward line. The new left-hand divisors are its remaining-source old anchors, its decorated overlap at $V_\alpha=v-1$, and its lower attachments to every other current block. The ordinary current block has no other overlap pole with ordinary blocks. The single decorated overlap is precisely the final loop in (1); it may be zero when the two physical bottoms coincide.

The chamber inequalities hold for every spectator tag:

* For a free spectator, a lower attachment has real part at most $-1/2$ and an upper attachment has real part at least $3/2$.
* For a spectator on $C_d$, a lower attachment lies outside $C_d$ to the left, and an upper attachment lies to the right of the common line, since $d<1/2$.
* For an old remaining-source anchor near $q_j-1$, the upper attachment of a current singleton is near $q_j$ inside $C_d$; upper attachments of longer current blocks lie to the right. Lower attachments stay left outside $C_d$.
* For an old deleted-source anchor near $v-1$, the current singleton's upper attachment is near $v$ and lies strictly inside $C_d$ on both promoted-root cycles because $c<d$. Longer upper attachments lie to the right; lower attachments stay left.

The last point is the reason for using $d>c$. It avoids placing a current singleton's upper attachment on its compact contour when the promoted root lies on $C_c$. Anchor-loop radii can be chosen below the fixed margins in these inequalities separately on the inner and outer promoted-root cycles.

For the distinguished decorated block itself, the selected ordinary root has lower attachment $V_\alpha=v-L$ and overlap $V_\alpha=v-1$, both left outside $C_d$ and distinct because $L\geq2$. Its upper attachment $V_\alpha=v+s_\alpha$ remains to the right. The current root's essential points $0,s_\alpha$ stay respectively inside and to the right, exactly as in the original chamber construction.

The complete lower-attachment residue is minus the merged density, both for ordinary targets and for appending below the decorated target. The latter follows from the top-gap mesh attachment coefficient one. Thus Cauchy's theorem gives $\mathcal C_\alpha=\mathcal T_\alpha^{\rm old}+\sum_\beta\mathcal I_{\mathcal P\downarrow(\alpha,\beta)}^{\rm dec}$, which is (4). The moving ordinary block has the same one-center decay as in the ordinary chamber, so the closing arc vanishes with previous cutoffs fixed. This is an identity for the entire signed operation, with its actual determinant residues, not an assumption that the anchor terms individually vanish.

## Termination

Apply (4) using any fixed deterministic selection rule for the current $T$ block. Every branch lowers the number of $T$ tags by exactly one:

* The compact branch changes the chosen $T$ to $C$.
* A lower merge deletes the chosen $T$ root; the target retains its prior tag.

Consequently the recursion ends after at most $k$ replacements. The result is a finite signed sum of terms of the form

\[
\left[\prod_{\gamma\in\mathcal C}\oint_{C_d}\frac{dV_\gamma}{2\pi i}\right]
\mathcal I_{L';s'}^{\rm dec}(v,V;q),
\qquad L'\geq L\geq2,
\tag{5}
\]

with one decorated block and all other blocks ordinary. A history with $j$ mergers has sign $(-1)^j$. Repeated resulting configurations are retained with their actual history multiplicity. No closed multiplicity or Möbius coefficient is needed for the finite identity.

Every source and every physical row remains present in (5); only its train membership and root integration have changed. In particular, the recursion does not take a new source deletion or shift a physical phase to a spectral node. Its finite terminal expansion has no remaining old-anchor loop, because the entire signed operations have been replaced, not because individual old loops were suppressed.

## Compact terminal transport

Each term (5) permits $v:C_\rho\to C_c$ after the remaining source integration. For a spectator top $|V_\gamma|=d$, shifted root divisors $v=V_\gamma+j$ with nonzero integer $j$ lie outside $|v|\leq c$, since

\[
|V_\gamma+j|\geq1-d>c.
\]

The unshifted coincidence $v=V_\gamma$ also lies outside because $d>c$. Thus the only crossed promoted-root poles are the simple unshifted-source contacts $v=a_i$.

At such a contact, all ordinary spectator physical and spectral nodes are $V_\gamma+$ integer and avoid the source disk. The exact multitrain first-determinant residue has the original-source alternant $\Delta(z)$ and the simple endpoint factor $1/[A'(a_i)B(a_i-1)]$. Its other dependence on $a_i$ is holomorphic. The decorated second factor retains $\Delta(q)B(a_i)/\mathcal D$ times a holomorphic quotient. Their complete contact source factor obeys

\[
\frac{\Delta(z)\Delta(q)B(a)}{\mathcal D(a,b)A'(a)B(a-1)}
=-\frac{\Delta(z^-)\Delta(q^-)}{\mathcal D(a^-,b)}
\prod_{a_j\ne a}\frac{a-a_j}{1-(a-a_j)^2}.
\tag{6}
\]

The top row phase cancels the original unshifted source phase at $a$. The shortened distinguished train ends at $a-1$, so its remaining phase is holomorphic in the source disk; all spectator phases are independent of $a$. Hence the selected $a$ integral of each crossed contact is zero with the other sources and spectator roots fixed.

Ordinary spectator coincidences on their common compact circle are interpreted through the complete density. Their usual common-kernel alternants and physical first-determinant zeros remain intact with the decorated block held separate, so the removable ordinary overlap divisors are not replaced by poles of an individual interpolation formula. One can first take generic spectator points and then use this continuation on the compact product cycle.

The promoted root's essential point at zero stays inside both circles. Every other distinguished phase endpoint and every spectator physical phase singularity remains outside the region of this promoted-root deformation. Compact Fubini and the individual contact cancellation therefore transport every term (5). The same finite inverse expansion applies on both promoted-root cycles. Summing the terminal identities proves (3).

## Retained reference and context

Equation (3) proves joint transport of the complete old signed product. It does not equate that product with

\[
\prod_\beta\left(\mathcal V_\beta-\sum_{q_j\in q}\mathcal A^-_{\beta,q_j}\right),
\tag{7}
\]

which omits the deleted-source reference. Their difference contains the genuine overlap blocks $\oint_{V_\beta=v-1}\mathcal I^{\rm dec}$. Already with one spectator, the block phase is $B_L(v)B_{s_\beta}(v-1)$ and has possible essential points $0,L,1,s_\beta+1$. The present proof never encloses or discards the latter points.

The theorem applies to a fixed positive-anchor occurrence for which the entire remaining ordinary spectator product (1) is present. A first-anchor selector, an earlier centering choice, or a history restriction can select only part of that product. Equation (3) must not be applied to such a partial selection without first proving that its missing terms are included with their actual weights. Likewise, additional positive anchors produce other decorations and are outside the one-gap inverse recursion proved here.

For this complete product, the original radial rank of the deleted shifted source also disappears after transport. In the compact terminal form (5), the promoted root lies on $C_c$ and all ordinary tops on $C_d$, outside the source bands. Every same-family source coincidence is removable: the two determinants retain their source alternants, and same-family scalar denominators have only shifts by one. Surviving source radii can therefore be put on common canonical family cycles while preserving $\max|b|<\min|a|$ and enclosing the same source-origin essential points. Different deleted-source ranks give the same complete compact value. This does not canonicalize an isolated marker block or a partially selected history family.

Thus the old-source dependence no longer obstructs promoted-root transport for this complete one-deletion product. The [minimal overlap calculation](rational-old-reference-nonzero.md) proves that its correction can survive all remaining source integrations, the spin mark and static subtraction. Converting the inherited product to an ordinary lower-order partition sum still requires that correction and the correct marked-occurrence versus first-anchor multiplicity.
