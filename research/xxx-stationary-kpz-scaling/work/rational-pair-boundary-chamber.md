# Rational pair boundary chamber

Date: 2026-11-15. Status: an exact finite indentation and band identity, not independently reviewed. No numerical simulation or quadrature was performed. No limit of the full source weight on a vanishing detour is asserted.

The free length-two train left on $\Re v=1/2$ in [the vertical chamber](rational-vertical-chamber.md) can be moved to its centered line with one common left detour around the entire source band. This deformation crosses no pole and creates no residue family. The corresponding right detour differs by one explicit positive band loop; that loop retains both source families and every join with an old anchor.

This supplies a complete finite contour prescription. It avoids taking a principal value at a pole moving with another integration variable. The band loop may be split into its residues only while old anchor roots remain generic on their retained loops, and the resulting sum is recombined before source cycles or vertical cutoffs are altered.

## Existing chamber and band disk

Start with a leaf of the finite vertical-chamber recursion after all free trains of length at least three have been centered. Its top-root contours are:

* Free length one: $\Re v=1/2$.
* Free length two: the still-unmoved line $\Re v=1/2$.
* Free length $s\geq3$: $\Re v=s/2$.
* Old anchors: small positive loops near $q_k-1$, of any length.
* New anchors: small positive loops near $b_j+1$, of length at least three.

The actual normalized, time-subtracted spin density on this configuration will be denoted $\mathcal F_{\mathcal P}(v;q)$. It includes both source families, the complete graph/counting mark, and all train interactions. One may instead retain the finite spatial-test polynomial supplied by the physical-window theorem; the operations below are linear in that complete source.

Fix $0<r<1/8$. At the finite coefficient level choose distinct source radii and anchor radii so that

\[
|q_j|<\frac r8,
\qquad
|v_\beta-(q_k-1)|<\frac r8
\quad\text{for every old anchor},
\tag{1}
\]

with the analogous bound for an existing positive anchor. The anchor radii are also smaller than the source separations. Consequently the source poles at $a_i+1,b_j+1$ and every old-anchor upper join $v_\beta+2$ lie in the disk

\[
\mathcal D_r=\{|v-1|<r\}.
\tag{2}
\]

All these choices are made before running the full finite-coefficient chamber. Source radii are not changed independently inside one already isolated residue leaf. Distinct radii are retained until the complete family has been recombined.

## Two centered indentations

Let $V_{2,L}(r)$ be the upward line $\Re v=1$, with the segment from $1-ir$ to $1+ir$ replaced by the **left** semicircle of $\partial\mathcal D_r$, traversed from bottom to top. Let $V_{2,R}(r)$ use the right semicircle instead. Neither contour intersects the disk's poles.

The left indentation keeps the entire disk to the right of the oriented contour. The right indentation keeps it to the left. Their exact oriented difference is

\[
\boxed{V_{2,R}(r)-V_{2,L}(r)=\partial\mathcal D_r,}
\tag{3}
\]

where the circle on the right is positively oriented. This is an equality of finite contour chains after their common vertical tails are identified, not a distributional boundary-value convention.

For the current free pair $\alpha$, define the complete band operation

\[
\mathcal B_\alpha(r)\mathcal F_{\mathcal P}
=\oint_{|v_\alpha-1|=r}\frac{dv_\alpha}{2\pi i}
\mathcal F_{\mathcal P}(v;q).
\tag{4}
\]

The spectator roots and both source sets remain integrated on their original retained contours.

## Complete pole check

For $s_\alpha=2$, the source-dependent endpoint denominator of the full spin residue has only the generic divisors

\[
v_\alpha=a_i,\ a_i-1,\ a_i+1;
\qquad
v_\alpha=b_j-1,\ b_j+1,\ b_j+2.
\tag{5}
\]

This follows from the exact endpoint factor in [the multitrain spin formula](rational-multitrain-dressed-determinant.md); its other reduced matrices have no additional source-dependent root denominator. The two bands inside (2), $a_i+1$ and $b_j+1$, are generically simple. A zero residue is allowed and is not discarded in advance.

The pair phase is

\[
B_2(v)=\exp\!\left[-\frac{it}{v(v-2)}\right]
\left(\frac{v}{v-2}\right)^m.
\tag{6}
\]

Its essential points zero and two lie outside the band disk. The point zero remains left of every contour in the deformation, and the point two remains right.

For any spectator train $\beta$ of length $s_\beta$, the only row-origin poles are

\[
v_\alpha=v_\beta-s_\beta,
\qquad v_\alpha=v_\beta+2.
\tag{7}
\]

For a free spectator, its lower join lies to the left of $\Re v=1/2$ and its upper join lies to the right of the centered detour. This remains true when another pair has already been placed on either indentation, since its real part stays between $1-r$ and $1+r$.

For a positive anchor near $q+1$ of length at least two, the lower join lies near $1-s_\beta\leq-1$, and the upper join lies near three. Neither is crossed. For an old anchor near $q-1$, the lower join lies to the left, but the upper join lies near $q+1$ and is contained in $\mathcal D_r$ by (1).

Therefore the complete band pole set is precisely

\[
\boxed{
v_\alpha=a_i+1,\qquad
v_\alpha=b_j+1,\qquad
v_\alpha=v_\beta+2\quad(\beta\text{ an old negative anchor}).
}
\tag{8}
\]

Every other pole is on the same side of the old line and either detour. In particular, no essential point or unlisted train overlap is treated as a simple source pole.

## Exact boundary operation

There are no poles in the region swept from the old line $V_0=\{\Re v=1/2\}$ to $V_{2,L}(r)$ while excluding $\mathcal D_r$. The actual one-center estimate from the vertical-chamber theorem is $O(v^{-6})$ for this length-two train, with spectator cutoffs fixed. The horizontal end caps therefore vanish. Consequently

\[
\boxed{
\mathcal V_0\mathcal F_{\mathcal P}
=\mathcal V_{2,L}(r)\mathcal F_{\mathcal P}
=\mathcal V_{2,R}(r)\mathcal F_{\mathcal P}
-\mathcal B_\alpha(r)\mathcal F_{\mathcal P}.
}
\tag{9}
\]

The preferred left prescription is thus an exact finite deformation with no new residue family. The right prescription exposes the complete correction required for placing the disk on the other side. Both are exact for the actual source, including its counting/spatial mark and time subtraction.

As in the parent chamber theorem, old vertical variables are truncated before applying (9), the new end-cap limit is taken with those spectators bounded, and the finite descendant family is retained before removing older cutoffs. No joint absolute Fubini theorem is assumed.

## Explicit content of the band loop

With generic source positions and old anchor roots still on their small loops, the poles in (8) are distinct. Cauchy's theorem then gives

\[
\begin{aligned}
\mathcal B_\alpha(r)\mathcal F_{\mathcal P}
={}&\sum_i\operatorname*{Res}_{v_\alpha=a_i+1}\mathcal F_{\mathcal P}
+\sum_j\operatorname*{Res}_{v_\alpha=b_j+1}\mathcal F_{\mathcal P}\\
&+\sum_{\beta\in\mathcal A^-}
\operatorname*{Res}_{v_\alpha=v_\beta+2}\mathcal F_{\mathcal P}.
\end{aligned}
\tag{10}
\]

This identity is taken before the spectator anchor loops are evaluated. It is not a prescription to exchange two residues at their non-normal intersection. When an old anchor root approaches its center, a moving join can approach a fixed source pole. Equation (4), or the complete sum (10), is the joint operation that remains valid there.

The train-join term has an explicit universal sign and normalization. Let the old anchor have length $s_\beta$. At its upper attachment,

\[
\boxed{
\operatorname*{Res}_{v_\alpha=v_\beta+2}\mathcal F_{\mathcal P}
=\mathcal F_{\mathcal P\uparrow(\alpha,\beta)},
}
\tag{11}
\]

where the pair is appended above the old train. The new length is $s_\beta+2$, and the new top is $u=v_\beta+2$. Indeed, the universal endpoint residue $2s_\beta/(s_\beta+2)$ multiplies the old internal factors $1/2$ and $1/s_\beta$ to give $1/(s_\beta+2)$. All spectator pair factors and the complete source-dependent quotient concatenate as in the established fusion theorem.

For an old root loop centered at $q_k-1$, the substitution $u=v_\beta+2$ translates it to a positive loop centered at $q_k+1$, with unchanged orientation and radius. Thus in the right-hand version of (9), the upper-join correction is a **negative** positive-anchor term of length at least three. Direct source residues in (10) create positive-anchor pair terms of length two. Their rational weights are the actual residues; they are not replaced by an unmodified lower-order source. The shifted-source channel can be evaluated further using [the full shifted-source anchor operation](rational-shifted-source-anchor.md).

Positive anchors of length at least two have no join in the band of any later free pair, by the pole check above. Hence processing all remaining pairs terminates after at most their initial number. The left choice adds no branch at all; the right choice introduces only the finite locations $q+1$ and consumes, rather than reproduces, the participating old negative anchor. There is no new unbounded sequence of contour locations in this boundary operation.

### Vanishing translated unshifted anchor

One part of the upper-join sum vanishes exactly after its old root loop is evaluated. Suppose the old root is anchored at an unshifted source $a_i-1$. After attaching the pair above it, the joined train has length $L=s_\beta+2\geq3$ and top $u$ integrated on the translated small loop around $a_i+1$.

The complete length-$L$ source-dependent pole list is

\[
u=a_j,\ a_j-1,\ a_j+L-1;
\qquad u=b_j-1,\ b_j+1,\ b_j+L.
\]

None of its unshifted poles lies near $a_i+1$ when $L\geq3$. The shifted poles near $b_j+1$ remain outside the translated loop because the distinct source radii and smaller anchor radius were fixed before the operation. The essential points $0,L$ also lie outside. Finally, none of the train-join poles lies in this small loop: free roots give lower joins to its left and upper joins to its right, old negative anchors give upper joins near $L-1\geq2$, and positive anchors of length at least two give lower joins near $1-s\leq-1$.

Thus the complete joined density is holomorphic inside that translated root loop, and

\[
\boxed{
\oint_{u\sim a_i+1}\frac{du}{2\pi i}\,
\mathcal F_{\mathcal P\uparrow(\alpha,\beta)}=0,
\qquad L\geq3.
}
\tag{11a}
\]

This is a grouped-loop cancellation after the generic pair fusion, before restoring equal source radii. It does not assert that the original negative anchor vanishes. For an old anchor at $b_j-1$, the translated center $b_j+1$ is a genuine shifted-source endpoint of the longer train, so the same argument does not remove that channel. Direct positive unshifted anchors of length two also remain outside (11a), since their own endpoint list contains $a_i+1$.

## Controlled free-train geometry

The left arc has a useful sign property. Write $v=1+x+iy$ on it, with $x\leq0$ and $x^2+y^2=r^2$. For every $m\geq0$,

\[
\left|\frac{v}{v-2}\right|^m\leq1,
\qquad
|B_2(v)|\leq
\exp\left[\frac{|t|r^2}{(1-r^2)^2}\right].
\tag{12}
\]

On the unchanged vertical portions the modulus is exactly one. The full derivation, including the corresponding right-arc bound, is in [the pair-detour estimate](rational-pair-detour-bound.md).

For free trains with tops

\[
v_\alpha=\frac{s_\alpha}{2}+x_\alpha+iy_\alpha,
\]

where $x_\alpha=0$ except on pair detours, the universal Cauchy factor has the bi-Gram bound

\[
\boxed{
\left|\det\left[\frac1{v_\alpha-v_\beta+s_\beta}\right]\right|
\leq\prod_\alpha
\frac1{\sqrt{(s_\alpha+2x_\alpha)(s_\alpha-2x_\alpha)}}
\leq e^{k_2r^2/[2(1-r^2)]}\prod_\alpha\frac1{s_\alpha}.
}
\tag{13}
\]

Here $k_2$ is the number of free pairs. This is a bound on the free–free determinant only. Anchored roots generally do not lie in the half-plane needed for that bi-Gram representation, and neither their determinant nor their source-dependent coupling is bounded by (13).

On the finite physical window $n,m=O(1+|t|)$, choose, for example,

\[
r(t)=\rho(1+|t|)^{-2},\qquad 0<\rho<\frac18.
\tag{14}
\]

The combined upper amplification from all free-pair row phases and the free–free universal determinant is then

\[
\left[1+O\big((1+|t|)^{-2}\big)\right]
\prod_{\alpha\ {m free}}s_\alpha^{-1},
\tag{15}
\]

with the window constants fixed. This controls growth, not closeness to the undeformed phase: the spatial factor on the left arc can still produce damping. The centered difference at positive spin separation is handled as the three generating separations $m-1,m,m+1$, all nonnegative, so the sign gain survives that operation.

For (14), the source and anchor radii in (1) are selected inside the disk before repeating the entire finite-coefficient chamber. The already established finite-order/spatial approximation error is unchanged because each such change is an exact contour identity. No endpoint majorant at shrinking source radius is used to justify a new infinite-order exchange.

## Scope of the boundary prescription

The length-two band no longer prevents an exact representation with every free train on its centered line except for an explicitly retained small left arc. Equivalently one may use the right arc and the complete band correction (10). Both choices retain the original source poles and old-anchor joins with their signs.

The arc itself is not proved negligible. The source-dependent factor and the anchored contributions may concentrate near the shrinking band, and (12)–(15) do not estimate them. The theorem therefore makes no assertion that an unindented $\Re v=1$ integral exists termwise, or that a principal value can replace the grouped operation. A true zero-radius boundary value would require an additional bound on that complete source-weighted group.

The remaining analytic problem is the summed source/anchor weight on this now fully specified contour family, including the rational insertion in source-removal operations. No KPZ profile follows from the boundary geometry alone.
