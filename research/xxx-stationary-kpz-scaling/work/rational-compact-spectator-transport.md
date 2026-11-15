# Compact spectator promoted-root transport

Date: 2026-11-15. Status: analytic derivation, not independently reviewed. The source contact proof applies to a compact ordinary spectator, and a single deleted anchor makes the equal-root diagonal removable. This supplies the compact part of a joint contour regrouping with an old anchor referencing the deleted source.

## Configuration

Let $\mathcal I(v,V;a,b)$ be the complete normalized density for two physical trains, including their first-determinant internal residues, actual second-kernel dressing, physical phases, and counting factor. The first train has length $L\geq1$, top $v$, and one deleted top anchor, so its spectral mesh is

\[
X=(v-L,v-L+1,\ldots,v-1,v+1,v+2).
\tag{1}
\]

The second train is ordinary, has length $t\geq1$, top $V$, and mesh

\[
Y=(V-t,V-t+1,\ldots,V+1).
\tag{2}
\]

The physical rows remain $v-L+1,\ldots,v$ and $V-t+1,\ldots,V$. An external accumulated anchor scalar may multiply the density throughout. All remaining sources have distinct radii below $\epsilon_0<c<1/2$. Write $C=\{|x|=c\}$ positively oriented and let $C_\rho$ be the inherited promoted-source circle, below every remaining unshifted source radius and avoiding all source circles. The spectator is integrated on $C$.

## Root diagonal

For fixed $V\in C$, all possible physical root divisors have the form $v=V+j$ with $j\in\mathbb Z$. If $j\ne0$, then

\[
|V+j|\geq1-c>c.
\tag{3}
\]

Thus only $v=V$ could obstruct increasing the promoted-root radius to $c$. It is removable in the complete density.

Indeed, at $v=V$ let $m=\min(L,t)$. The physical first-determinant pair factor has pole order

\[
m-e,\qquad e=1+\mathbf1_{L=t}.
\tag{4}
\]

The two meshes in (1)–(2) share the $m$ consecutive nodes from $V-m$ through $V-1$ and the node $V+1$, hence exactly $m+1$ nodes. The spectral second determinant therefore vanishes to order at least $m-1$. Its product with (4) has pole order at most

\[
(m-e)-(m-1)=1-e\leq0.
\tag{5}
\]

This uses the complete first-determinant endpoint zero, including the extra zero for equal physical bottoms. It applies also when either train is a singleton. Other scalar factors are holomorphic near this diagonal on the present contours, so (5) proves removability of the full density. Consequently $C\times C$ is a legitimate compact product cycle with the density continued through its removable diagonal.

The single-deletion assumption is material. For a longer top gap, the two mesh nodes above $v-1$ need not include $v+1$, and (5) need not hold.

## Source contact

Away from the removable diagonal, the only promoted-root source poles in $|v|<c$ are simple $v=a_i$ contacts. The first residue has the form

\[
\operatorname*{Res}_{\mathcal T}\det M_\kappa
=\frac{\Delta(z)}{Q(v)}\mathcal G_\kappa(v;z),
\quad Q=A B(\cdot-1),
\]

and the dressed second factor has the form

\[
\mathcal U_X=\frac{\Delta(q)B(v)}{\mathcal D(a,b)}\mathcal V(v;q).
\tag{6}
\]

The functions $\mathcal G_\kappa$ and $\mathcal V$ are holomorphic on a neighborhood of every contact source disk for fixed $V\in C$. Their possible selected/spectator denominators are at $v=V+j$, and the source contact stays strictly inside $|a|<\epsilon_0<c$. The singleton factorization needed for the first identity in (6) is exact: its compressed first-determinant row has the factor $Q(v)/P_{\rm row}'(v)$, cancelling one of its two apparent endpoint denominators. No phase derivative is generated.

Let $a=a_i$, let $a^-$ omit this source, and put $\mathscr S_{\ell,r}=\Delta(z)\Delta(q)/\mathcal D$. The actual contact source factor is

\[
\boxed{
\mathscr S_{\ell,r}(a,b)\frac{B(a)}{A'(a)B(a-1)}
=-\mathscr S_{\ell-1,r}(a^-,b)
\prod_{a_j\in a^-}\frac{a-a_j}{1-(a-a_j)^2}.
}
\tag{7}
\]

This retains and cancels both powers of every mixed source denominator. The top physical row at $v=a$ cancels the source phase at $a$. For $L\geq2$, the remaining selected train has top $a-1$ and bottom $a-L+1$, whose spatial factor and energy are

\[
\frac{a-1}{a-L},\qquad \frac{L-1}{2(a-L)(a-1)}.
\tag{8}
\]

They and the reciprocal spatial factor are holomorphic in the contact source disk. For $L=1$, the selected train phase disappears completely. The spectator phase is independent of $a$. Hence the complete contact is holomorphic in $a$ throughout its disk and

\[
\oint_{a_i}\operatorname*{Res}_{v=a_i}\mathcal I(v,V;a,b)\,\frac{da_i}{2\pi i}=0
\tag{9}
\]

for every fixed $V\in C$, holding all other sources fixed.

## Compact transport theorem

For fixed separated sources and $V\in C$, enlarge $C_\rho$ to a circle of radius $r<c$, then let $r\uparrow c$. Equation (3) excludes nonzero root shifts, (5) makes the limiting equal-root diagonal removable, and the only crossed source residues are (9). The origin phase singularity remains inside both promoted-root circles. All relevant contours are compact, and the diagonal has a holomorphic extension, so the final limit and contour integrations are legitimate without any improper-integral assertion. Therefore

\[
\boxed{
\oint_{a,b}\oint_{V\in C}\oint_{v\in C_\rho}\mathcal I
=\oint_{a,b}\oint_{V\in C}\oint_{v\in C}\mathcal I.
}
\tag{10}
\]

All differentials have the usual $1/(2\pi i)$ normalization. The equality holds at every integer generating separation, finite complex time, and counting parameter near one. It commutes with the full counting Hessian, spatial difference, and time subtraction.

## Joint regrouping consequence

Suppose $L\geq2$ and the spectator's inherited signed operation is

\[
\mathcal T_{\rm old}
=\mathcal V_0-\sum_{q\ \rm remaining}\mathcal A_{q-1}-\mathcal A_{v-1}.
\tag{11}
\]

The loop at $V=v-1$ is retained as an actual moving loop. When the ordinary spectator is moved from its compact circle to the upward line, the additional disjoint lower attachment is $V=v-L$, whose residue is minus the merged density. Its spectral attachment has two shared adjacent nodes and preserves the single top gap with coefficient one. The exact grouped contour identity is consequently

\[
\mathcal T_{\rm old}\mathcal I
=\mathcal C_V\mathcal I-\mathcal I_{\rm merged}(v).
\tag{12}
\]

The sign follows from $\mathcal C_V=\mathcal V_0-\sum\operatorname{Res}$ and $\operatorname{Res}_{V=v-L}\mathcal I=-\mathcal I_{\rm merged}$. At $t=L-1$ the putative overlap at $V=v-1$ is removable, so its loop is zero; (12) still applies. Existing grouped vertical-cutoff and delayed-anchor prescriptions remain part of (12).

Apply (10) to the first term of (12), and the complete-train anchor transport theorem to its merged length-$L+t$ term. This transports the promoted root of the entire grouped operation after the remaining source integrations. The moving old-anchor loop has been regrouped before transporting $v$, so the argument does not silently move that loop through source bands.

For $L=1$, compact transport (10) still holds, but (12) does not have a separate merger term. The lower attachment $V=v-L$ then coincides with the old-reference divisor $V=v-1$ and is already included in its single loop. Its two meshes share only one node, so its local residue also need not be a single merged top-gap mesh. Under the same complete pole list, the grouping is simply $\mathcal T_{\rm old}\mathcal I=\mathcal C_V\mathcal I$.
