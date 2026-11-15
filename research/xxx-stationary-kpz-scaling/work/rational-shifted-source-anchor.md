# Rational shifted source anchor

Date: 2026-11-15. Status: exact complete source-anchor operation, not independently reviewed. No numerical quadrature or simulation was performed. The local theorem retains its induced source contour order; it does not identify the resulting term with an undeformed lower-order compact coefficient.

The second deformation in [the vertical chamber](rational-vertical-chamber.md) crosses shifted-source anchors at the top $v=b+1$ of a train of length $s\geq3$. The same local algebra also applies to length two when a boundary prescription crosses that anchor. Removing the top row and its original shifted source cancels their phase. The complete rational operation is an explicit one-row or two-row insertion in the remaining second kernel, with universal normalized factor $-1/(2n^2)$. For a complete single train, that insertion becomes a simple scalar product over the remaining common source coordinates.

The first determinant deletion law is proved separately in [the anchor first determinant](rational-anchor-first-determinant.md). The second-kernel contraction, including all three local poles when $s\geq3$, is derived in [the anchor second determinant](rational-shifted-anchor-second-determinant.md).

## Configuration

Fix an order-$n$ coefficient with sources

\[
z=(a_1,\ldots,a_\ell,1+b_1,\ldots,1+b_r),
\qquad q=(a,b),\qquad n=\ell+r,
\]

and a row partition into consecutive trains. Select one shifted source $b$ and one train of length $s\geq2$, with top $v$. Take every internal train residue before taking the anchor residue in

\[
\epsilon=v-b-1.
\tag{1}
\]

At the anchor the selected train has rows $b-s+2,\ldots,b,b+1$. Delete its top row $b+1$ and the original source $z_*=b+1$. The shortened train has length $s-1$ and top $b$; all other trains remain present. Set

\[
A(x)=\prod_{i=1}^{\ell}(x-a_i),\qquad
B_-(x)=\prod_{b_j\ne b}(x-b_j),\qquad
Q_-(x)=A(x)B_-(x-1),
\]

\[
N_-(x)=A(x-1)B_-(x),
\qquad
P_-(x)=\prod_{\text{remaining rows }w}(x-w).
\tag{2}
\]

Sources within each family retain the distinct radii prescribed in the chamber construction. Initially assume all other root and source divisors are separated; the identities then continue meromorphically on their prescribed iterated contours.

## Kernel insertion

Let $G_x$ be the row vector

\[
G_x=(g(x-q'_1),\ldots,g(x-q'_{n-1})),
\qquad g(y)=\frac1{y(y^2-1)},
\tag{3}
\]

where $q'$ is the remaining common source list after deleting $b$.

Define $\mathfrak A_b$ on the shortened coefficient by changing only its second kernel matrix:

* For $s=2$, replace the row at $b$ by
    \[
    G_{b+1}+\frac12G_b.
    \tag{4}
    \]
* For $s\geq3$, replace the two rows at $b-1,b$, in that order, by
    \[
    G_{b-1}+\frac12G_b,
    \qquad
    G_{b+1}+\frac12G_b.
    \tag{5}
    \]

Every other kernel row is unchanged. In particular, the scalar row factors $N_-(w)$, the first determinant, all physical row positions, and every phase stay at the shortened configuration. The appearances of $G_{b+1}$ in (4)–(5) are kernel insertions; they do not restore the removed row phase or move a remaining integration variable.

Let $\mathcal J_{n,\mathcal T}$ denote the normalized generating density after the selected train partition residues, including $1/[2^n(n!)^2]$, its counting factor, both determinants and all source/row phases. Then the complete anchor identity is

\[
\boxed{
\operatorname*{Res}_{v=b+1}\mathcal J_{n,\mathcal T}
=-\frac1{2n^2}\,
\mathfrak A_b\mathcal J_{n-1,\mathcal T_-}.
}
\tag{6}
\]

The source differential $db/(2\pi i)$ becomes the differential of the shortened top. No source-sector multiplicity, train permutation factor or contour-crossing sign is added in (6); it is the positively oriented local residue for the chosen labelled source and train. Those factors remain as specified by the chamber history.

## Determinant and dressing cancellation

For the proof, place the selected train last in the row order and the selected shifted source last in its source family. Such reorderings do not change the full product of the two determinants. The [first-determinant deletion law](rational-anchor-first-determinant.md) gives

\[
\operatorname*{Res}_{v=b+1}
\operatorname*{Res}_{\mathcal T}\det M_\kappa
=-\frac{Q_-(b)}{P_-'(b)}
\operatorname*{Res}_{\mathcal T_-}\det M^-_\kappa.
\tag{7}
\]

It retains the complete $\kappa$ dependence and every cross-train interaction. The dressed second factor is regular as a function of the fused root at this anchor, but its value must be taken after resolving the simultaneous kernel poles.

Let

\[
\mathcal D_n=
\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{j,j'}(b_j-b_{j'}-1)
\prod_{i,j}(b_j-a_i)^2,
\]

and let $\mathcal D_-$ be the same expression with $b$ removed. The exact source ratio is

\[
\frac{\mathcal D_n}{\mathcal D_-}
=(-1)^r A(b)^2B_-(b-1)B_-(b+1).
\tag{8}
\]

The second determinant and its complete source dressing obey

\[
\boxed{
\mathcal U_n\big|_{v=b+1}
=(-1)^{\ell+n-2}
\frac{\mathcal D_-}{\mathcal D_n}
N_-(b+1)P_-'(b)
\mathfrak A_b\mathcal U_-.
}
\tag{9}
\]

To see the insertion in (9), first suppose $s\geq3$. The selected source column has poles at each of the last three rows $b-1+\epsilon,b+\epsilon,b+1+\epsilon$, with residues $1/2,-1,1/2$. The middle scalar row factor contains $w-b=\epsilon$, cancelling their common pole. Cofactor expansion, with the last source column fixed, leaves the two-row exterior expression

\[
\frac12G_{b-1}\wedge G_b
+G_{b-1}\wedge G_{b+1}
+\frac12G_b\wedge G_{b+1}
=\left(G_{b-1}+\frac12G_b\right)
\wedge\left(G_{b+1}+\frac12G_b\right).
\tag{10}
\]

This is exactly (5). For length two there is no row $b-1$, and the same expansion gives (4). The remaining scalar row factors and the cofactor signs give (9). In particular, omitting the pole at $b-1$ would incorrectly replace the two-row insertion by a one-row operation for every longer train.

Multiplying (7) by (9), and using $Q_-(b)=A(b)B_-(b-1)$ and $N_-(b+1)=A(b)B_-(b+1)$, gives

\[
-\frac{Q_-(b)}{P_-'(b)}
(-1)^{\ell+n-2}\frac{\mathcal D_-}{\mathcal D_n}
N_-(b+1)P_-'(b)=-1.
\tag{11}
\]

Indeed, the scalar products cancel by (8), and the residual parity is $\ell+n-2-r=2\ell-2$, which is even. All interpolation denominators and source dressings disappear from this combined prefactor. Finally,

\[
\frac{1/[2^n(n!)^2]}{1/[2^{n-1}((n-1)!)^2]}
=\frac1{2n^2},
\]

which proves the normalization in (6).

## Counting and dynamical source

Deleting one shifted source and one row keeps $\ell$ fixed. The explicit counting factor on both sides is therefore $\kappa^{m-\ell}$. The removed row and original source positions coincide, so their phase ratio is one, and

\[
\frac{\prod_{j=0}^{s-1}b_{m,t}(b+1-j)}{b_{m,t}(b+1)}
=\prod_{j=0}^{s-2}b_{m,t}(b-j).
\tag{12}
\]

Thus (6) holds at every finite time and separation, before the counting derivative. The insertion and its scalar are independent of $\kappa,m,t$, so

\[
\boxed{
\operatorname*{Res}_{v=b+1}
2\Delta_m\left.\partial_\kappa^2\mathcal J_{n,\mathcal T}\right|_1
=-\frac1{2n^2}\,
\mathfrak A_b\left[
2\Delta_m\left.\partial_\kappa^2\mathcal J_{n-1,\mathcal T_-}\right|_1
\right].
}
\tag{13}
\]

The same statement holds with the exact $t=0$ subtraction already included. The spatial difference is the complete one: in particular it differentiates the $m$ dependence of the counting prefactor through the neighboring generating separations. Equation (13) leaves no spin-source operation behind in the anchor scalar.

## Complete single-train specialization

If the selected train contains all $n=s$ rows, the insertion reduces to an explicit multiplier. The closed single-train products give

\[
\frac{\mathcal U_s|_{v=b+1}}{\mathcal U_{s-1}}
=\frac{(s+1)!}{4(s-1)}
\frac{B_-(b)}{A(b+2)B_-(b-1)B_-(b+2)},
\tag{14}
\]

while (7) contributes $-Q_-(b)/(s-2)!$. Including the coefficient ratio $1/(2s^2)$ therefore yields

\[
\boxed{
\operatorname*{Res}_{v=b+1}\mathcal J_s
=-\frac{s+1}{8s}
\frac{A(b)B_-(b)}{A(b+2)B_-(b+2)}
\mathcal J_{s-1}\big|_{\text{shortened top}=b}.
}
\tag{15}
\]

Here $\mathcal J_{s-1}$ uses the ordinary second kernel, with the remaining sources and the shortened full train. Formula (14) follows by taking the ratio of the two dressed endpoint products and using (8); hence it includes all source families. It is not obtained by setting an individual unfused kernel row equal to its pole value.

Equivalently, the determinant insertion itself satisfies

\[
\frac{\det G_{\rm inserted}}{\det G_{\rm ordinary}}
=\frac{s(s+1)}4
\prod_{q'_j}\frac{b-q'_j}{b+2-q'_j}
\tag{16}
\]

for the shortened complete train. Both (15) and (16) are meromorphic identities, interpreted without division at zeros of the denominator determinant. Their scalar is independent of the counting and space/time variables, so (15) also holds for the complete spin mark and time-subtracted source.

For $s=2$ with one unshifted source $a$, writing $d=b-a$ gives the multiplier $-3d/[16(d+2)]$. The original normalized generating anchor is

\[
\frac{3\kappa^{m-1}(\kappa-1)}{32d(d+1)(d+2)}
\frac{b_{m,t}(b)}{b_{m,t}(a)},
\]

before any mixed-sector multiplicity, as required. The nontrivial rational multiplier in (15) is essential even in this minimal case.

## Induced contour and scope

The right side of (6) or (15) inherits its shortened top contour from the removed shifted source variable $b$. It is not the original compact row circle. In particular, the shortened top lies inside every unshifted source circle in the fixed nested prescription, and retains its actual order relative to the other distinct shifted-source circles. [The complete-train contour theorem](rational-anchor-contour-transport.md) now proves this transport after source integration for a complete train and every permitted consecutive chain. Several interacting trains, extra marker dependencies and their new decorated collisions remain outside that theorem.

There is a complete transport calculation in the mixed two-row example displayed above. Enlarge the shortened $b$ circle from inside $|a|=\epsilon$ to the standard row circle $|b|=c$, with $\epsilon<c<1/2$. The only crossed pole is $b=a$, and its residue is

\[
\operatorname*{Res}_{b=a}
\frac{3\kappa^{m-1}(\kappa-1)}{32(b-a)(b-a+1)(b-a+2)}
\frac{b_{m,t}(b)}{b_{m,t}(a)}
=\frac{3\kappa^{m-1}(\kappa-1)}{64}.
\]

The remaining $a$ contour integral of this constant vanishes. The essential point $b=0$ stays inside both row contours, and the shifted rational poles stay outside. Thus the complete source-integrated two-row example permits this inner-to-outer transport at every finite time, also after the spin mark and static subtraction. For a longer train, the contact leaves a nontrivial shortened train depending on the contact source; this calculation alone does not prove its subsequent integral vanishes.

The anchor is taken only after internal train fusion, as required by the chamber recursion. Generic spectator roots may remain on retained anchor loops; their eventual source pinning is a separate ordered operation. The theorem gives one exact anchor insertion in a general train partition. [The consecutive-anchor recurrence](rational-anchor-chain.md) propagates the modified rows by variable-mesh Schur elimination and evaluates a complete-train chain explicitly. [The history multiplicity theorem](rational-anchor-history-multiplicity.md) retains the induced-cycle average and the distinction between one distinguished anchor and a whole nonempty-anchor family. Neither result supplies the missing contour transport automatically.

These identities resolve the complete new shifted-source anchor as an explicit reduced-order kernel operation. They do not estimate the sum of anchor histories, restore standard lower-order contours without residues, or determine a dominant train sector or long-time profile. The original chamber signs, source assignments, branch multiplicities and grouped cutoff prescription remain intact.
