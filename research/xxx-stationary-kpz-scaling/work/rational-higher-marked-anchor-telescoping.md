# Higher marked-anchor telescoping

Date: 2026-11-15. Status: exact fixed-order multivariate history telescope, source normalization, and finite fugacity reconstruction, not independently reviewed. The canonical compact-integral identity uses the separately established [multiple-anchor joint transport theorem](rational-multiple-anchor-transport.md). No numerical calculation was performed. No infinite-order or long-time conclusion is asserted.

For $j$ ordered marked positive-anchor occurrences at original order $n$, deleting their distinct shifted sources leaves $N=n-j$ rows and $j$ distinguished $h=1$ prefixes. The ordinary spectator history sum telescopes in every prefix length. Its only surviving lower boundary is $j$ decorated pairs and $n-3j$ ordinary singletons. The derivative coefficient is exactly $2^{-n}/(n-3j)!$, times the remaining source-sector factor $1/(\ell!r!)$. There is no $1/j!$ in the derivative; that factor belongs to Taylor reconstruction.

The contour realization uses the full multiple-prefix source-contact and diagonal-divisibility theorem, with every inherited ghost marker retained. It is not inferred from the one-prefix theorem alone. Common promoted-root circles are interpreted through that theorem's finite compact normal form, rather than by assigning separate residues to coincident marker loops.

## Marked polynomial and degree

Use the long-train second-stage polynomial $\mathscr P_n(\zeta)$ defined in [the one-marked theorem](rational-marked-anchor-telescoping.md). Each parent train of length at least three has signed operation

\[
\mathcal B_S(\zeta)
=\mathcal V_S-\sum_q\mathcal A_q^-
-\zeta\sum_b\mathcal A_b^+.
\tag{1}
\]

Lengths one and two have no $\zeta$ factor; length two retains the left detour. Then $\mathscr P_n(1)=Q_n$. Write

\[
\mathscr M_{n,j}=\mathscr P_n^{(j)}(1),
\qquad \mathscr M_{n,0}=Q_n.
\tag{2}
\]

A chamber leaf with $a$ positive anchors contributes its signed physical weight $(a)_j=a!/(a-j)!$ times to (2). Thus the $j$ selected occurrences are ordered and belong to distinct parent trains. The parameter $\zeta$ is independent of the physical counting field $\kappa$.

Every eligible parent train consumes at least three of the original $n$ rows, so

\[
\deg\mathscr P_n\leq D_n:=\lfloor n/3\rfloor,
\qquad \mathscr M_{n,j}=0\quad(j>D_n).
\tag{3}
\]

The bound is attained by the allowed branch combinatorics: $D_n$ length-three trains and the remaining zero, one, or two rows realize $D_n$ positive-anchor slots. After source integration or a counting/time specialization, the leading coefficient may cancel. Thus (3) is the universal polynomial degree bound, not a claim that the integrated physical polynomial has exact degree $D_n$ at every parameter value. In a fixed parent sector with $R$ shifted sources, same-source exclusion further bounds the degree by $\min(R,D_n)$.

## Distinct source deletion

Two selected ordinary parent trains cannot take their simple positive anchors at the same shifted source. This is the same-source exclusion in [the joint-source anchor theorem](rational-joint-source-anchor.md): after multiplying by their two simple source-pole coordinates, the complete bare train-pair density is holomorphic and retains a zero at coincident upper endpoints. Its double residue is zero. Here every selected parent length is at least three, so no singleton double pole or length-two boundary exception occurs.

For $j$ distinct selected sources, the positive residue axes are normal at generic source points. A deletion on one selected train leaves the previous stencils on the other disjoint selected row sets intact. In its anchor coordinate, every previously decorated prefix row is finite at generic distinct source positions; only the selected train's local three-row source poles contribute to the cofactor. The one-anchor determinant and dressing cancellation therefore repeats with the other stencils retained. For unnormalized complete densities,

\[
\operatorname{Res}_{\text{one selected anchor}}\mathcal U_m
=-\mathcal U_{m-1}^{\rm dec}.
\tag{4}
\]

Iterating on the $j$ different trains gives $(-1)^j$ times the density with one $h=1$ prefix on each. The $j$ selected contour crossings supply another $(-1)^j$, leaving positive coefficient one. This is not a consecutive $h=j$ decoration on a single train. The physical top/source phases cancel at each deletion, and the number of unshifted sources remains unchanged.

For a parent source sector $\ell+R=n$, there are exactly

\[
(R)_j=\frac{R!}{(R-j)!}
\tag{5}
\]

injective source assignments to the $j$ ordered marked trains. Noninjective assignments vanish by the preceding exclusion. At this stage each surviving assignment keeps its actual promoted-root contours and every old-source reference.

## Analytic input

Let the remaining sources be $q=(a,b)$, with $\ell+r=N$, and let the ordered distinguished prefixes have lengths $\mathbf L=(L_1,\ldots,L_j)$, each at least two, and tops $\mathbf v=(v_1,\ldots,v_j)$. Every other train is ordinary. The multiple-anchor transport theorem proves the following complete-product statement, rather than a collection of independently transported anchor terms.

* An ordinary block has the inherited signed operation
    \[
    \mathcal T^{\rm old}_\beta(\mathbf v;q)
    =\mathcal V_{0,\beta}
    -\sum_{q_i\in q}\mathcal A^-_{\beta,q_i}
    -\sum_{a=1}^{j}\mathcal M_{\beta,a},
    \qquad
    \mathcal M_{\beta,a}:V_\beta\sim v_a-1.
    \tag{6}
    \]
    Its forward compact chamber has only this terminal operation and lower attachments to ordinary blocks or one of the fixed prefixes. A lower attachment below a prefix preserves its single top-gap decoration with coefficient one.
* For the whole product of (6), the inherited promoted-root cycles can be jointly transported to canonical compact cycles inside the ordinary singleton circle $C_d$. Source-contact cancellations and all prefix-prefix intersections are included. First use distinct radii $\epsilon<c_a<d<1/2$; the theorem's jointly holomorphic compact normal form then permits a common radius $c$, with $\epsilon<c<d<1/2$. This continuation is applied to the complete grouped operation.
* In the complete inverse compact expansion, the surviving same-family source cycles can be moved to canonical radii while keeping $\max|b|<\min|a|$. Consequently all injective deleted-source rank assignments have the same canonical complete-product value. No individual ghost-marker block is asserted to be rank independent.

The first bullet is the local modified-chamber law; the latter two are the multiple-prefix joint transport and source-rank theorem. Its proof retains the promoted-root diagonal zeros needed to cancel every other prefix's source-contact denominator, including at multiple intersections. This supplies the analytic input for every fixed $j$ used below. Its stated scope remains essential: normal parent lengths at least three, one top-gap decoration per selected prefix, distinct deleted sources, and the entire signed spectator product.

## Multivariate history identity

Let $|\mathbf L|=\sum_aL_a\leq N$ and $p=N-|\mathbf L|$. Denote the complete unnormalized density with these ordered prefixes and ordinary spectator lengths $\mathbf s$ by $\mathcal U^{(j)}_{N;\mathbf L;\mathbf s}$. It excludes occupation/factorial normalization and source-sector multiplicity. Define, at fixed sources and promoted tops,

\[
F_{N,\mathbf L}
=\frac1{p!}\oint_{C_d^p}
\mathcal U^{(j)}_{N;\mathbf L;1,\ldots,1}
\prod_{i=1}^{p}\frac{dW_i}{2\pi i},
\tag{7}
\]

and

\[
G_{N,\mathbf L}
=\sum_{k=0}^{p}\frac1{k!}
\sum_{\substack{s_1,\ldots,s_k\geq1\\\sum s_b=p}}
\left[\prod_{b=1}^{k}\mathcal T_b^{\rm old}\right]
\mathcal U^{(j)}_{N;\mathbf L;s_1,\ldots,s_k}.
\tag{8}
\]

The empty composition is present only for $p=0$. Signed products retain the finite grouping specified by the joint transport theorem.

Start with the $p$ labelled ordinary singletons in (7), while none of the $j$ distinguished prefixes is ever selected for processing. A terminal target consists of an ordered tail of $d_a$ ordinary labels appended below each prefix, and an unordered collection of ordered spectator trains partitioning the remaining labels. The deterministic recursion has exactly one history for every such target. Indeed, current blocks remain intervals of their target trains. A selected block that contains a final spectator head terminates with (6); every other block attaches below the unique current block ending at its target predecessor, possibly one of the distinguished prefixes. These branches are forced and legal, and the procedure ends after exactly $p$ selections. Prefix-prefix joins do not occur in this recursion.

For fixed tail sizes $\mathbf d$ and an ordered spectator composition $(s_1,\ldots,s_k)$, the number of assignments to all ordered slots is

\[
\frac{p!}{\prod_a d_a!\prod_b s_b!}
\prod_a d_a!\prod_b s_b!=p!.
\tag{9}
\]

Only the spectator blocks are unordered, giving a factor $1/k!$ after division by the input $p!$. There is no $1/j!$, because the marked prefixes retain their indices even when their lengths or decorations coincide. Consequently

\[
\boxed{
F_{N,\mathbf L}
=\sum_{\substack{\mathbf d\geq0\\|\mathbf d|\leq N-|\mathbf L|}}
G_{N,\mathbf L+\mathbf d}.
}
\tag{10}
\]

This is an exact finite combinatorial consequence of the modified-chamber law, with no additional interleaving or tail factorial.

## Finite-difference telescope

Extend $F$ and $G$ by zero outside $L_a\geq2$, $|\mathbf L|\leq N$. Let $E_af(\mathbf L)=f(\mathbf L+\mathbf e_a)$. These shifts commute and are nilpotent on the finite simplex. Inverting (10) gives

\[
\boxed{
G_{N,\mathbf L}
=\prod_{a=1}^{j}(1-E_a)F_{N,\mathbf L}
=\sum_{A\subseteq[j]}(-1)^{|A|}
F_{N,\mathbf L+\mathbf1_A}.
}
\tag{11}
\]

Sum over $L_a\geq2$, $|\mathbf L|\leq N$. The coefficient of $F_{N,\mathbf M}$ is

\[
\sum_{A\subseteq\{a:M_a\geq3\}}(-1)^{|A|}.
\]

It is zero unless every $M_a=2$, when it is one. The zero extension removes all upper-simplex boundary terms. Thus

\[
\boxed{
\sum_{\substack{L_1,\ldots,L_j\geq2\\|\mathbf L|\leq N}}
G_{N,\mathbf L}=F_{N,(2,\ldots,2)}.
}
\tag{12}
\]

For $N<2j$, both sides vanish. Since $N=n-j$, this is again the threshold $n\geq3j$.

## Parent factorial and compact formula

After differentiating the exact parent partition polynomial $j$ times, all unmarked factors at $\zeta=1$ recombine to the old signed operations. A term with $k+j$ total trains has coefficient $1/(k+j)!$. Selecting $j$ ordered distinct trains gives $(k+j)!/k!$ choices, leaving exactly $1/k!$. The selected parent lengths are $S_a=L_a+1\geq3$. Thus the selected length vector runs over precisely the simplex in (12).

The parent source/occupation coefficient is $2^{-n}/(\ell!R!)$. By joint transport and source-rank canonicalization, the injective source choices (5) all have the same canonical value. Set $r=R-j$ and $N=n-j=\ell+r$. The coefficient becomes

\[
\boxed{
\frac1{2^n\ell!R!}\frac{R!}{(R-j)!}
=\frac1{2^n\ell!r!}
=\frac1{2^j}\frac1{2^N\ell!r!}.
}
\tag{13}
\]

No further row-label factor is inserted: the parent partition formula already counted all row assignments. Equations (4) and (13) include every local sign and occupation change.

Let $\mathcal C^{(j)}=C_c^j$ denote the canonical promoted-root product cycle, with its joint compact-normal-form interpretation. Combining the telescope and normalization yields the exact fixed-order identity

\[
\boxed{
\mathscr P_n^{(j)}(1)
=\frac1{2^n(n-3j)!}
\sum_{\ell+r=n-j}\frac1{\ell!r!}
\oint_q\oint_{\mathcal C^{(j)}}\oint_{C_d^{n-3j}}
\mathcal U^{(j)}_{n-j;(2,\ldots,2);1,\ldots,1}
\frac{d^jv\,d^{n-3j}W}{(2\pi i)^{n-2j}},
\quad 1\leq j\leq D_n.
}
\tag{14}
\]

The source differential in $\oint_q$ has $n-j$ variables. Each distinguished physical pair is $v_a-1,v_a$, with its own retained two-row stencil

\[
G_{v_a-1}+\tfrac12G_{v_a},\qquad
G_{v_a+1}+\tfrac12G_{v_a}.
\tag{15}
\]

All source-column deletions have already been performed. The first determinant, scalar dressing and phases use the actual physical rows. The prefixes in (14) are ordered. The displayed coefficient has no $1/j!$.

For $j=0$, the same formula with no distinguished pair is the original compact coefficient, with singleton factor $1/n!$. For $j=1$, (14) is the established one-marked compact-pair identity. For higher $j$, it combines the multivariate history and scalar normalization above with the separate multiple-prefix contour theorem. It does not extend that theorem to partially selected marker products or longer top-gap decorations.

## Polynomial reconstruction

The analytic theorem holds for every fixed $1\leq j\leq D_n$ in this family. Therefore (14), together with $\mathscr M_{n,0}=Q_n$, determines the entire finite positive-anchor polynomial:

\[
\boxed{
\mathscr P_n(\zeta)
=\sum_{j=0}^{D_n}\frac{(\zeta-1)^j}{j!}\mathscr M_{n,j}.
}
\tag{16}
\]

This is where the factor $1/j!$ first enters. In particular, the complete nonempty-positive-anchor family counted once is

\[
\boxed{
\mathscr P_n(1)-\mathscr P_n(0)
=\sum_{j=1}^{D_n}\frac{(-1)^{j+1}}{j!}\mathscr M_{n,j}.
}
\tag{17}
\]

If $C_{n,a}=[\zeta^a]\mathscr P_n(\zeta)$ is the signed family with exactly $a$ positive anchors, then

\[
C_{n,a}
=\frac1{a!}\sum_{k=0}^{D_n-a}\frac{(-1)^k}{k!}\mathscr M_{n,a+k}.
\tag{18}
\]

These are finite polynomial identities; they require no infinite-order interchange. The full counting Hessian, spatial difference and time subtraction commute with every local identity, the finite history algebra, and the canonical integral formula. Further physical cancellations may reduce polynomial degree, and no all-$n$ bound or limiting profile follows solely from this reconstruction.
