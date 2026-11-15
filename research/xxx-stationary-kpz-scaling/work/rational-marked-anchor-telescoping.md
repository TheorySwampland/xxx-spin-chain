# One-marked positive-anchor telescoping

Date: 2026-11-15. Status: exact fixed-order history and normalization theorem, not independently reviewed. No numerical calculation was performed. The result concerns the unrestricted marked-occurrence sum for the long-train positive anchors. It is not the full nonempty-anchor family counted once, and it does not estimate its long-time behavior.

At original order $n=N+1$, the complete sum with one distinguished positive-anchor occurrence collapses to one compact integral: an $h=1$ decorated pair and $N-2$ ordinary singleton rows. The coefficient is exactly $\tfrac12$ times the reduced occupation/source-sector factor $2^{-N}/(\ell!r!)$, with the singleton factorial $(N-2)!$ included below. The proof retains the deleted-source reference in the entire old signed spectator product, transports that product jointly, and then telescopes its exact modified-chamber partition sum.

The analytic contour input is [the complete deleted-source signed-product transport theorem](rational-inherited-product-transport.md). The source deletion itself is [the full shifted-source anchor operation](rational-shifted-source-anchor.md). The [fixed-order train partition formula](rational-train-partition-sum.md) supplies the parent normalization.

## Density and nested compact contour

Fix $N\geq2$ remaining rows and sources $q=(a,b)$, with $\ell+r=N$. Write

\[
\mathcal U^{\rm dec}_{N;L;s_1,\ldots,s_k}(v,V;q)
\tag{1}
\]

for the complete unnormalized generating density after the prescribed internal train residues. The distinguished train has physical length $L\geq2$, top $v$, and top gap $h=1$ in its second-kernel mesh. Every spectator train is ordinary. The total length is $L+\sum_\beta s_\beta=N$. This density includes both determinants, every scalar dressing and cross-train factor, counting dependence, and physical phase; it excludes $1/[2^N(N!)^2]$ and source-sector multiplicity. Equivalently, it is $2^N(N!)^2$ times the normalized density used in the transport theorem.

Appending an ordinary train below the distinguished train preserves this decoration, with coefficient one in the positive lower-fusion branch. Ordinary-to-ordinary fusion has the same coefficient. These are the exact modified-chamber residue laws of the cited transport theorem; no bare-kernel row-selection rule is reapplied to the decorated rows.

Choose radii

\[
\max|q_j|<\epsilon<c<d<\frac12,
\qquad \max|b_j|<\min|a_i|,
\tag{2}
\]

with the usual interpretation when a source family is empty. The promoted distinguished top will be integrated on $C_c=\{|v|=c\}$, while compact ordinary spectator roots use $C_d=\{|V|=d\}$. The strict inequality $c<d$ is part of the prescription. It keeps a current ordinary singleton's upper attachment to a deleted-source reference near $v$ strictly inside its compact contour.

At fixed $v$, define the complete inherited operation for each ordinary train by

\[
\mathcal T^{\rm old}_\beta(v;q)
=\int_{\operatorname{Re}V_\beta=1/2}^{\uparrow}\frac{dV_\beta}{2\pi i}
-\sum_{q_j\in q}\oint_{V_\beta=q_j-1}\frac{dV_\beta}{2\pi i}
-\oint_{V_\beta=v-1}\frac{dV_\beta}{2\pi i}.
\tag{3}
\]

The final loop remembers the deleted shifted source. It is retained throughout the argument. The whole operation (3), including that loop, is what appears in every partition factor below.

## Two finite functions

At fixed sources and distinguished top, put $p=N-L$ and define

\[
\boxed{
F_{N,L}(v;q)
=\frac1{(N-L)!}
\oint_{C_d^{N-L}}
\mathcal U^{\rm dec}_{N;L;\underbrace{1,\ldots,1}_{N-L}}(v,W;q)
\prod_{i=1}^{N-L}\frac{dW_i}{2\pi i}.
}
\tag{4}
\]

For $L=N$, the empty product is understood. Define the spectator partition sum

\[
\boxed{
G_{N,L}(v;q)
=\sum_{k=0}^{N-L}\frac1{k!}
\sum_{\substack{s_1,\ldots,s_k\geq1\\s_1+\cdots+s_k=N-L}}
\left[\prod_{\beta=1}^{k}\mathcal T^{\rm old}_\beta(v;q)\right]
\mathcal U^{\rm dec}_{N;L;s_1,\ldots,s_k}(v,V;q).
}
\tag{5}
\]

The empty composition occurs only when $L=N$. The fixed-order finite grouping from the transport theorem is sufficient for (5); the proof does not assume an unproved absolute bound for arbitrary decorated re-expansions.

## Modified-chamber history bijection

Apply the forward modified chamber to the $p$ labelled ordinary singletons in (4), keeping the distinguished train fixed and never selecting it. At each step choose an unprocessed ordinary block by a fixed deterministic rule. Its compact operation has the exact expansion

\[
\mathcal C_\alpha
=\mathcal T^{\rm old}_\alpha
+\sum_{\substack{\beta\ne\alpha\\\beta\text{ ordinary}}}
\mathcal F_{\alpha\downarrow\beta}
+\mathcal F_{\alpha\downarrow0},
\tag{6}
\]

where $0$ denotes the distinguished block and each fusion appends the current block below its target. A terminal $\mathcal T^{\rm old}$ block may still receive later lower attachments. The distinguished block's physical top and top-gap decoration remain fixed.

A terminal datum consists of an ordered tail of $j$ ordinary labels appended below the distinguished prefix, together with an unordered collection of ordered ordinary spectator trains partitioning the other $p-j$ labels. There is exactly one history for each such datum.

To reconstruct it, every current block is kept as an interval of its target ordered train. If the selected ordinary block contains the head of its final spectator train, its only compatible branch is $\mathcal T^{\rm old}$. Otherwise its top has an immediate predecessor in the target train, lying at the bottom of exactly one other current block. Append the selected block below that predecessor block; the target may be the distinguished train. These choices are legal and forced. A different branch would create a permanent incorrect adjacency or terminal head. Each step removes one unprocessed ordinary root, so the reconstruction ends after exactly $p$ steps.

Fix $j$ and an ordered spectator composition $(s_1,\ldots,s_k)$ of $p-j$. Assigning the $p$ ordinary labels to the ordered tail and ordered spectator slots gives

\[
\binom pj\,j!\,(p-j)!=p!.
\tag{7}
\]

Listing the $k$ spectator trains in every order counts each unordered labelled terminal datum $k!$ times. This action is free even if some lengths coincide, since the labelled trains are distinct. Division by the input factor $p!$ in (4) therefore leaves exactly $1/k!$. There is no remaining $j!$, binomial, or factor depending on the distinguished prefix length.

Consequently the complete forward expansion is

\[
\boxed{
F_{N,L}=\sum_{j=0}^{N-L}G_{N,L+j}.
}
\tag{8}
\]

The identities hold with the finite contour grouping inherited from (6). Equivalently, one may average the allowed deterministic selection rules over ordinary-row relabellings: the compact left side is unchanged and the resulting grouped right side has precisely the coefficients in (7). No equality between separately divergent decorated terms is required.

Subtracting the same formula for $L+1$ proves

\[
\boxed{
G_{N,L}=F_{N,L}-F_{N,L+1},
\qquad F_{N,N+1}:=0.
}
\tag{9}
\]

In particular,

\[
\boxed{\sum_{L=2}^{N}G_{N,L}=F_{N,2}.}
\tag{10}
\]

For example, at $N=3$ the sole ordinary singleton in $F_{3,2}$ either terminates with $\mathcal T^{\rm old}$ or attaches below the decorated pair. Thus $F_{3,2}=G_{3,2}+G_{3,3}$ directly, including the deleted-source loop in the first term.

## The actual marked parent sum

To specify the left side to which (10) applies, introduce an auxiliary bookkeeping parameter $\zeta$ in the finite second-stage chamber polynomial. For a parent train of length $S\geq3$, replace its contour operation by

\[
\mathcal B_S(\zeta)
=\mathcal V_S-\sum_{q_j^{\rm old}}\mathcal A^-_{q_j^{\rm old}}
-\zeta\sum_{b_j^{\rm old}}\mathcal A^+_{b_j^{\rm old}},
\tag{11}
\]

where $\mathcal V_S$ is the centered free line and $\mathcal A^+$ is the positive local loop at top $b_j^{\rm old}+1$. Length one uses its centered line and old anchors. Length two uses the left detour and old anchors, so it carries no positive-band fugacity. Let $\mathscr P_n(\zeta)$ be the exact finite partition expression with these operations. Then

\[
\mathscr P_n(1)=Q_n,\qquad
\mathscr M_n:=\left.\partial_\zeta\mathscr P_n(\zeta)\right|_{\zeta=1}.
\tag{12}
\]

The parameter $\zeta$ is separate from the physical counting field $\kappa$. A chamber leaf with $a$ positive anchors contributes its signed physical weight $a$ times to $\mathscr M_n$. Thus (12) is the unrestricted marked-occurrence sum. It is neither the coefficient of a single-anchor-only family nor the entire nonempty-anchor family counted once.

After differentiating, all unmarked train operations at $\zeta=1$ recombine by the established contour identity to their original old signed operation $V_0-\sum A^-$. This recombination is made with the marked positive loop still retained. Hence the selected source deletion produces exactly one distinguished decorated train and the full ordinary spectator product (3), with no other explicit positive decoration. This is why the joint transport theorem applies; a first-anchor selector or a partial centering context would not supply the same product.

In the parent ordered partition sum, differentiating a train factor selects one train among $k+1$ blocks and changes $1/(k+1)!$ into $1/k!$. Write its length as $S=L+1\geq3$. Its spectators have total size $n-S=N-L$ and exactly the weights in (5).

## Local sign and occupation factor

The local normalized deletion law at parent order $n$ is

\[
\operatorname{Res}_{V=b+1}\mathcal J_n
=-\frac1{2n^2}\mathcal J_N^{\rm dec},
\qquad N=n-1.
\]

Since $\mathcal J_n=\mathcal U_n/[2^n(n!)^2]$, this is equivalently

\[
\boxed{\operatorname{Res}_{V=b+1}\mathcal U_n=-\mathcal U_N^{\rm dec}.}
\tag{13}
\]

The minus sign of the marked crossing in (11) cancels the minus sign in (13). No additional row-label factor is inserted here: the exact parent partition sum has already accounted for every row assignment.

Let the parent sector have $\ell+R=n$, and put $r=R-1$. Its coefficient before selecting the shifted source is

\[
\frac1{2^n\ell!R!}.
\tag{14}
\]

Each of its $R$ shifted-source labels is eligible. The selected source differential becomes the distinguished top differential. Its inherited top contour depends on the selected source rank, so those $R$ contributions are not equated before transport.

For each spectator composition, the joint transport theorem first moves that inherited top to $C_c$ while retaining all of (3). Its finite inverse expansion puts the ordinary spectators on $C_d$ and absorbs every old-marker operation into the complete compact sum. In each compact terminal integrand, both source determinants give the same-family alternants; no same-family collision pole remains in the small disk. Same-family denominator shifts are nonzero integers, physical and spectral node-source denominators are separated by (2), and source phase singularities at zero stay enclosed. Therefore the surviving sources can be moved to canonical family cycles while keeping $\max|b|<\min|a|$. Mixed collisions are never crossed.

All $R$ selected-source ranks consequently give the same canonical complete-product integral. This equality uses the whole transported product, not an independently isolated deleted-source loop. Thus (14) times $R$ becomes

\[
\boxed{
\frac{R}{2^{N+1}\ell!R!}
=\frac12\frac1{2^N\ell!r!}.
}
\tag{15}
\]

The explicit physical counting factor is unchanged by deleting a shifted source, and the removed row/source phases cancel. Therefore no counting or dynamical source operation is left behind in the coefficient (15).

## Closed fixed-order identity

Combining (5), the transport and source-rank identification, and (15) gives

\[
\mathscr M_{N+1}
=\frac12\frac1{2^N}
\sum_{\ell+r=N}\frac1{\ell!r!}
\oint_q\oint_{C_c}\frac{dv}{2\pi i}
\sum_{L=2}^{N}G_{N,L}(v;q).
\tag{16}
\]

Apply the exact telescope (10). The result is

\[
\boxed{
\mathscr M_{N+1}
=\frac12\frac1{2^N}
\sum_{\ell+r=N}\frac1{\ell!r!}
\oint_q\oint_{C_c}\frac{dv}{2\pi i}
F_{N,2}(v;q),
\qquad N\geq2.
}
\tag{17}
\]

Equivalently, with every normalization displayed,

\[
\boxed{
\mathscr M_{N+1}
=\frac1{2^{N+1}(N-2)!}
\sum_{\ell+r=N}\frac1{\ell!r!}
\oint_q\oint_{C_c}\oint_{C_d^{N-2}}
\mathcal U^{\rm dec}_{N;2;1,\ldots,1}(v,W;q)
\frac{dv\,d^{N-2}W}{(2\pi i)^{N-1}}.
}
\tag{18}
\]

The source differentials in $\oint_q$ are $d^\ell a\,d^r b/(2\pi i)^N$. The distinguished physical pair is $v-1,v$. Its two second-kernel rows are

\[
G_{v-1}+\frac12G_v,\qquad
G_{v+1}+\frac12G_v,
\qquad G_x=(g(x-q_j))_j.
\tag{19}
\]

The first determinant, scalar dressing and physical phases use the actual pair rows $v-1,v$, together with the $N-2$ ordinary singleton positions. All internal train-residue constants are already included in $\mathcal U^{\rm dec}$; (18) introduces no extra pair factor.

Every contour identity and scalar factor is independent of $\kappa,m,t$. Thus (17)–(18) hold at the generating-source level and after the complete physical counting Hessian, spatial difference and exact time subtraction. In the preferred left-pair chamber, $\mathscr M_1=\mathscr M_2=0$ because there is no eligible parent train of length at least three.

This is a closed identity for the full unrestricted one-marked occurrence sum at each original order. It incorporates the generally nonzero deleted-source overlap through the signed-product telescope. It does not set that overlap to zero or identify $\mathscr M_n$ with $Q_n$. The subsequent [higher-mark theorem](rational-higher-marked-anchor-telescoping.md) reconstructs the entire finite anchor polynomial, and [the marked-series bound](rational-marked-series-convergence.md) proves its growing-order summability. The large-time profile remains unevaluated.
