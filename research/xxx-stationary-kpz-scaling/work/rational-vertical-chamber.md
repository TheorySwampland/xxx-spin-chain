# Rational vertical chamber

Date: 2026-11-15. Status: an exact finite-window contour reorganization, not independently reviewed. No numerical simulation or quadrature was performed. The limiting profile remains unresolved.

The compact row contours can be replaced by a complete, finite recursion of interacting train contours and source-anchor contours. Every crossed divisor is retained. A second deformation centers every free train of length at least three, introducing a second explicit anchor family. Essential singularities remain on their prescribed sides throughout. Length two retains a source-band obstruction and is not silently moved to its centered line.

The construction below is stated with ordered, grouped limits of vertical cutoffs. The subsequent [fixed-order integrability theorem](rational-chamber-absolute-integrability.md) proves absolute convergence of each bare leaf on these prescribed cycles, allowing its finite-order row cutoffs to be reordered. This does not give an absolute sum over an unbounded family of orders. Applied after [the finite weak-observable cutoff](hydrodynamic-rational-window.md), the construction changes no error term: the resulting finite contour expression still represents the physical Schwartz pairing up to the established exponentially small remainder. [The partition formula](rational-train-partition-sum.md) gives the resulting closed finite-order sum without labelled histories.

## Full row density

Fix an integration order $n$, a source assignment $z=(a,1+b)$, a counting parameter near one, and finite $m,t$. Write $q=(a,b)$. Choose distinct source radii within each family, with

\[
\max|b|<\min|a|,
\qquad \max|q_j|<\epsilon\ll c=\frac14.
\tag{1}
\]

For each fixed $n$, all source radii can be chosen inside arbitrarily small prescribed bands. Their distinctness gives a positive lower bound on every same-family source separation along the product cycles. The original source-contour theorem permits this choice. Equal family radii will be restored only after recombining the complete finite family of deformation terms.

Let $\mathcal F_n(w;q)$ be the actual row density, including both determinants, the full counting dependence, and the row/source phase. It may already include the second counting derivative, centered spatial difference, time subtraction, or the finite spatial-test polynomial. The [row-forest selection theorem](rational-row-forest-selection.md) gives

\[
\mathcal F_n(w;q)=\Phi_n(w)H_n(w;q),
\qquad
\Phi_n(w)=\prod_{i<j}\frac{(w_i-w_j)^2}{(w_i-w_j)^2-1},
\tag{2}
\]

where $H_n$ is symmetric and holomorphic across all row-pair divisors and row coincidences away from source and essential divisors. All source dependence remains in $H_n$; it is not replaced by a product of one-train weights.

The initial row cycle is $C_0^n$, where $C_0=\{|w|=c\}$ is positively oriented.

## Train state

A state of the recursion is a partition of the original row labels into consecutive trains. A train of length $s_\alpha$ is parameterized by its top coordinate $v_\alpha$:

\[
w_{\alpha,j}=v_\alpha-j,
\qquad 0\leq j<s_\alpha.
\tag{3}
\]

Its row phase is exactly

\[
\boxed{
B_s(v)=\prod_{j=0}^{s-1}b_{m,t}(v-j)
=\exp\!\left[-\frac{its}{2v(v-s)}\right]
\left(\frac{v}{v-s}\right)^m.
}
\tag{4}
\]

The two essential points are $v=0$ and $v=s$. The source factors $b_{m,t}(z_j)^{-1}$ are left unchanged.

The complete internal pair residue has universal factor

\[
\boxed{
D_{\mathcal P}(v)
=\det_{\alpha,\beta}\frac1{v_\alpha-v_\beta+s_\beta},
\qquad
\mathcal F_{\mathcal P}(v;q)
=D_{\mathcal P}(v)H_n(w_{\mathcal P}(v);q).
}
\tag{5}
\]

This uses the orientation in which a train is first written from its bottom to its top, with internal differences $w_{j+1}-w_j-1$. The universal internal residue is $1/s$ for a single train. The equivalent pair-product form retains every interaction between trains.

For a current train $\alpha$ of length $s$ and another train $\beta$ of length $r$, the only row-origin poles in $v_\alpha$ are

\[
v_\alpha=v_\beta-r,
\qquad
v_\alpha=v_\beta+s.
\tag{6}
\]

All partial-overlap divisors are removable. At the lower attachment,

\[
\boxed{
\operatorname*{Res}_{v_\alpha=v_\beta-r}
\mathcal F_{\mathcal P}(v;q)
=-\mathcal F_{\mathcal P\downarrow(\alpha,\beta)}(v;q),
}
\tag{7}
\]

where the current train is appended below train $\beta$, the new length is $s+r$, and its top remains $v_\beta$. This follows from the universal endpoint residue $-sr/(s+r)$ and the internal factors $1/s$, $1/r$. The source-dependent holomorphic factor is simply evaluated on the joined train. Equation (7) is an identity of meromorphic functions of all spectator roots, prior to any source-anchor integration.

## First chamber

Fix the upward vertical line

\[
V_0=\left\{\frac12+iy:y\in\mathbb R\right\}.
\tag{8}
\]

Each train root has one of three tags:

* **Unprocessed:** its root contour is $C_0$.
* **Free:** its root contour is $V_0$.
* **Anchored:** its root contour is a small positive circle around some $q_k-1$.

The anchor radii are smaller than the source separations in (1) and smaller than $c/8$. They are chosen distinct when necessary. These loops are retained as loops until all row-pair residues have been performed; they are not replaced immediately by a pinned-source formula.

Choose an unprocessed train $\alpha$ by any fixed deterministic rule. Deform its top contour from $C_0$ to $V_0$, closing to the left. For fixed generic spectator roots, the newly enclosed poles are exactly:

1. The lower attachments $v_\alpha=v_\beta-s_\beta$ to every other train.
2. The source anchors $v_\alpha=q_k-1$, for all original source labels $k$.

Here “newly enclosed” means inside the left half-plane bounded by $V_0$ but outside $C_0$.

To check completeness, the original row-source divisor list is $w=a,a-1,b+1,b-1$. On a train (3), its source poles lie among $v=q_j+k$ with integers $-1\leq k\leq s$. The $k=0$ group remains inside $C_0$, and every $k\geq1$ group remains to the right of $V_0$. Only $k=-1$ is crossed. The complete train formulas may cancel some of these poles, but create no new source divisor.

Every lower attachment in (6) lies outside $C_0$ and to the left of $V_0$, regardless of the spectator tag. An upper attachment to an unprocessed or free train lies to the right. For an anchored spectator, its upper attachment is inside $C_0$ when the current length is one, and lies to the right of $V_0$ when the current length is at least two. It is therefore never newly crossed.

Finally, the essential point $v=0$ remains inside, and $v=s$ remains outside. No essential residue is discarded or approximated by a simple-pole residue.

With positive source-loop orientation and upward line orientation, the exact one-step operation is

\[
\boxed{
\begin{aligned}
\mathcal C_{\alpha}\mathcal F_{\mathcal P}
={}&\mathcal V_{\alpha}\mathcal F_{\mathcal P}
+\sum_{\beta\ne\alpha}
\mathcal F_{\mathcal P\downarrow(\alpha,\beta)}\\
&-\sum_{k=1}^{n}
\mathcal A_{\alpha,k}^{-}\mathcal F_{\mathcal P}.
\end{aligned}
}
\tag{9}
\]

The symbols mean integration in the current root over $C_0$, $V_0$, or a positive loop about $q_k-1$. All other root operations are retained. The plus sign in the fusion branch combines the negative residue in (7) with the minus sign in the contour difference. The free branch changes the tag to free; the source branch changes it to anchored. The fusion branch removes the current root, leaves the parent root's contour and tag intact, and increases its length.

In each branch the number of unprocessed trains decreases by one. The recursion therefore terminates after at most $n$ steps, with at most $(2n)^n$ labelled histories. Every leaf consists of disjoint consecutive trains, each either integrated on $V_0$ or on a retained source-anchor loop. Repeated histories may yield the same final configuration; they are retained with their actual multiplicity. No closed partition multiplicity is assumed.

Equation (9) is the complete finite chamber recursion. In particular, it does not append isolated train residues to the old compact integral. The free-line pieces and both anchor families are part of the same exact deformation.

## Why source pinning is delayed

Pair-residue classification was proved with generic free roots. A source residue taken first at an intersecting divisor can alter the local divisor count. The present recursion avoids that interchange: an anchor is represented by its small root loop, so later attachments are computed with the anchored root still generic on that loop. Fusion deviations are taken on smaller nested circles, and the root loop is evaluated afterward.

This keeps the pair-residue identities meromorphic in the anchor variable and makes (7) applicable. It also keeps any cancellation between repeated source assignments in the full leaf sum. No termwise simplification at coincident same-family source points is needed.

The distinct source radii in (1) are held fixed for the entire finite recursion and its full branch sum. Only after recombination may they be deformed back to the convenient equal-family radii of the original coefficient. Individual anchored terms are not asserted to be integrable on a product cycle with coincident source points.

## One-center decay and cutoff order

The closure at infinity in (9) has a direct estimate for the actual source. For a train of length $s$, with every other row or train center fixed generically,

\[
\boxed{
\mathcal F_{\mathcal P}(v_\alpha;q)=O(|v_\alpha|^{-3s})
\qquad (|v_\alpha|\to\infty).
}
\tag{10}
\]

The bound holds uniformly when the remaining variables lie in fixed compact subsets avoiding their prescribed poles. The same power holds after the finite counting/spatial source operation and time subtraction. Its constant is not claimed uniform in the integration order.

Here is a proof retaining both determinants. In the arbitrary partial-train formula, the quotient $Q(x)/P_{\rm out}(x)$ has degree $s$ at infinity, so the selected scalar product is $O(v^{s^2})$. Every outside row of the first determinant is $O(v^{-s})$. The selected $s\times s$ minors of $C(v+x-z)=1/[(v+x-z)(v+x-z+1)]$, including their possible confluent derivative row, are

\[
O(v^{-s(s+1)}).
\]

This follows by divided differences in both row offsets and source arguments: the mixed derivative of orders $i,j$ is $O(v^{-2-i-j})$, and summing $i,j=0,\ldots,s-1$ gives the stated power. Laplace expansion then bounds the first-determinant train residue by

\[
O\big(v^{-s(n-s+1)}\big).
\tag{11}
\]

The analogous double divided-difference estimate for $g(v+x-q)$ starts with $v^{-3}$ and gives selected minors $O(v^{-s(s+2)})$. The dressing numerator has degree $ns$ in the moving train center. The complete dressed second determinant is therefore

\[
O\big(v^{s(n-s-2)}\big).
\tag{12}
\]

Multiplying (11) and (12) gives (10). Other train residues may be taken afterward on fixed local tori, preserving this power. The telescoped phase (4) tends to one uniformly in direction at infinity and introduces no growth.

The estimate justifies each one-center closing arc and each new vertical integral while the other center cutoffs are held fixed. It does **not** justify arbitrary joint Fubini operations when several centers tend to infinity together.

Accordingly, (9) is interpreted by finite cutoffs: keep every previously introduced vertical variable truncated, perform the next deformation, remove its closing arc with the spectators still bounded, and retain the resulting finite descendant sum before removing older cutoffs. Repeat this prescription through the finite recursion. The grouped limit exists because each step is an exact deformation of the preceding expression. A cancellation-dependent group is not separated into individual improper family integrals without an additional bound. This convention is part of the theorem, rather than an unstated absolute-convergence claim.

## Centering the free long train

The common top line $V_0$ is centered for length one only. A length-$s$ train has a real energy and a unit-modulus momentum factor on

\[
V_s=\left\{\frac s2+iy:y\in\mathbb R\right\}.
\tag{13}
\]

Moving to (13) is a second deformation. For the complete spin-marked source, the endpoint denominator in [the multitrain formula](rational-multitrain-dressed-determinant.md) gives the exact generic source list

\[
v=a_i,\ a_i-1,\ a_i+s-1;
\qquad
v=b_j-1,\ b_j+1,\ b_j+s.
\tag{14}
\]

All reduced moment and graph factors have no additional source-dependent root denominator. The two essential points remain $0,s$.

For every **free** train with $s\geq3$, deform $V_0$ to $V_s$ upward, one train at a time. The only crossed source band in (14) is

\[
v=b_j+1.
\tag{15}
\]

Its generic pole is simple. There is no crossed train-join pole:

* For another free root, either its top line is still $V_0$ or it is already $V_r$. Its lower attachment lies to the left of $V_0$, and its upper attachment lies to the right of $V_s$.
* For an old anchor near $q-1$, the upper attachment is near $s-1>s/2$ and the lower one stays to the left.
* For a new anchor near $b+1$, its length is at least three. Its lower attachment lies near $1-r<1/2$, while its upper attachment lies near $1+s>s/2$.

These inequalities have a fixed margin for small source and anchor radii. The essential point zero stays left, and the point $s$ stays right. The resulting exact second-stage rule is

\[
\boxed{
\mathcal V_0\mathcal F_{\mathcal P}
=\mathcal V_s\mathcal F_{\mathcal P}
-\sum_{j\in b}\mathcal A_{\alpha,j}^{+}\mathcal F_{\mathcal P},
\qquad s\geq3,
}
\tag{16}
\]

where $\mathcal A^+$ is a positive loop about $b_j+1$. It is kept as a loop, with the same grouped-cutoff and delayed-source convention as before. All new anchors have length at least three, so the join-exclusion argument remains valid at every later second-stage step.

The free length-one roots already lie on their centered line. Free length-two roots are deliberately left on $V_0$: their natural line passes through the $a_i+1$ and $b_j+1$ bands, and can also meet a join with an old anchor. An indentation or boundary-value prescription with its additional residues is still required there.

On any subset consisting entirely of centered free trains, the universal factor is the Gram determinant

\[
\det\left[
\frac1{(s_\alpha+s_\beta)/2+i(y_\alpha-y_\beta)}
\right],
\]

with exact bound

\[
0\leq \det[\cdots]\leq\prod_\alpha\frac1{s_\alpha}.
\tag{17}
\]

Their row phases have modulus one. The remaining source-dependent factor, interactions with anchored roots, and uncentered length-two roots are still present. Equation (17) assigns no positivity to the complete physical source.

## Finite physical window

Apply the two stages to every coefficient in the finite expression supplied by [the rational-window theorem](hydrodynamic-rational-window.md), with its original time subtraction and spatial-test polynomial retained. The number of rows, source variables, roots and residue histories is finite at each time. Therefore the exact deformation changes neither its source normalization nor its previously established error

\[
O\big(\|\varphi\|_\infty e^{-ct}\big).
\tag{18}
\]

The resulting global family contains centered free trains of every length except two, old $q-1$ anchors, new $b+1$ anchors of length at least three, and the complete interactions among them. No length cutoff independent of time, or dominance of the centered free family, is inferred.

The [exact static grading](rational-static-grading.md) gives a stringent global cancellation constraint: the original static order-$n$ coefficient has counting zero of order $n$, even though its individual train or source-anchor residues generally have only a simple zero. The finite chamber family must obey that constraint after recombination. Static subtraction is kept throughout so that these known static pieces are not mistaken for surviving dynamic contributions.

## Next cancellation

A new $b+1$ anchor has top row $v=b+1$ equal to its original shifted source. Its phase cancels that source exactly:

\[
\frac{B_s(v)}{b_{m,t}(v)}=B_{s-1}(v-1).
\tag{19}
\]

Thus the anchored phase becomes a train of length $s-1$ with top near zero, after removing that row/source pair. This suggests a concrete order-lowering identity for the **complete** new-anchor weight. It has not been proved here. The lower row simultaneously lies at the common source coordinate $b$, so a bare cofactor argument would ignore a non-normal intersection.

The current theorem supplies the complete finite deformation and locates that remaining algebraic target. Uniform estimates of the summed anchor families, treatment of the length-two boundary band, and evaluation of the collective centered-train expression at $m\asymp t^{2/3}$ remain necessary for the specified KPZ profile.
