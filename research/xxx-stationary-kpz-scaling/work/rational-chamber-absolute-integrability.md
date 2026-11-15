# Absolute integrability of a finite rational chamber

Date: 2026-11-15. Status: fixed-order absolute-integrability theorem with complete power-counting argument, not independently reviewed. No numerical calculation was performed. The constants are not controlled as integration order or time grows.

Every fixed-order bare leaf of [the vertical chamber](rational-vertical-chamber.md) is jointly absolutely integrable in its free roots. This includes the centered long-train chamber and [the left pair-detour prescription](rational-pair-boundary-chamber.md). The bound is uniform on the prescribed compact, separated source and anchor cycles. Consequently, at a fixed original order, its row cutoff chronology can be removed by ordinary absolute Fubini. This strengthens the earlier grouped-limit construction; it does not supply a summable estimate for an unbounded family of orders or a long-time profile.

Here a bare leaf means the actual complete density obtained by the original row-train residues, with both determinants and their source dressing retained. Local source-anchor operations taken on fixed compact loops are included by Cauchy's formula. An arbitrary further contour expansion of a decorated kernel is not covered merely because that kernel arose from one deletion.

## Fixed cycle and true pole set

Fix original order $n$, train lengths, finite nonnegative generating separation $M$, time $t$, and counting parameter in a compact neighborhood of one. Keep the distinct source radii and the nested anchor loops chosen for the finite chamber. The sources and retained anchor variables range over compact cycles avoiding their prescribed divisors.

For a free train of length $s_\alpha$, write its top as $v_\alpha$. Initially every free top lies on $\Re v_\alpha=1/2$. In the second chamber, long free trains lie on $\Re v_\alpha=s_\alpha/2$ and length-two roots use the retained left detour. Let $k$ be the number of unbounded free roots.

The complete rational density has only the following root-dependent divisor types after cancelling removable factors:

* Train joins $v_\alpha-v_\beta+s_\beta=0$ and their reversed versions.
* The source endpoints listed in the exact multitrain formula.
* Bare phase endpoints $v_\alpha=0,s_\alpha$; the rational factors of the phase have poles only there.

The row-pair theorem removes partial-overlap divisors. The remaining denominators in the first two classes are products of linear factors. The actual cycles separate every true pole from the integration path. On a common vertical line their absolute values are comparable, with fixed-order constants, to $1+|y_\alpha-y_\beta|$ or $1+|y_\alpha|$, where $y_\alpha=\Im v_\alpha$. The same comparison holds on centered free lines. Compact portions of pair detours and anchor loops are treated as bounded spectator variables.

The row phases are uniformly bounded on these fixed cycles at fixed $M,t$. On the common line, $|v/(v-s)|\leq1$ for $M\geq0$, and the rational energy is bounded. Centered phases have unit modulus for real time. The finite left arcs are bounded by the pair-detour theorem. Source and anchor phases are bounded on their compact cycles. Thus it suffices to prove absolute integrability of the complete rational factor.

## Simultaneous cluster degree

Translate several nonempty clusters of rows to infinity. Let the total number of moving physical rows be $p$, and let their cluster sizes be $p_1,\ldots,p_a$, with $\sum p_\nu=p$. In cluster $\nu$, set

\[
w_i=R\xi_\nu+\eta_i,
\]

where the nonzero $\xi_\nu$ are distinct and the internal offsets $\eta_i$ remain in fixed compact sets. The other $n-p$ rows and every source remain bounded. The statement below concerns generic offsets first and then the complete meromorphic continuation through removable row divisors.

In either row choice of the first determinant, a moving row in cluster $\nu$ has scalar factor $O(R^{p_\nu})$: its source numerator has degree $n$, and its denominator has $n-p_\nu$ factors coupling to the other clusters and bounded rows. Their product over moving rows is $O(R^{\sum p_\nu^2})$. Each bounded outside row of the first determinant is $O(R^{-p})$.

After expanding the selected row choices, the remaining moving-row minors use the common kernel

\[
C(x-z)=\frac1{(x-z)(x-z+1)},
\]

with bounded shifts of the row arguments. For a $p\times p$ minor, column divided differences in the bounded source coordinates supply $p(p-1)/2$ powers of $R^{-1}$. Row divided differences within cluster $\nu$ supply $p_\nu(p_\nu-1)/2$ more. The base kernel contributes $R^{-2p}$. These estimates also hold for confluent rows by taking their divided-difference limits. Therefore the first determinant is bounded by the power

\[
\begin{aligned}
d_1
&=\sum_\nu p_\nu^2-2p-\frac{p(p-1)}2
-\sum_\nu\frac{p_\nu(p_\nu-1)}2-p(n-p)\\
&=\frac12\sum_\nu p_\nu^2+\frac12p^2-p-pn.
\end{aligned}
\tag{1}
\]

This bound follows by Laplace expansion over the moving rows and the finitely many row choices; its constant may depend on $n$.

For the second kernel $g(w-q)$ the base power is $R^{-3p}$. The same source and within-cluster divided differences apply. Its complete row dressing has degree $np$ in the moving rows. Hence the dressed second determinant has degree at most

\[
d_2=np-3p-\frac{p(p-1)}2
-\sum_\nu\frac{p_\nu(p_\nu-1)}2
=np-2p-\frac12p^2-\frac12\sum_\nu p_\nu^2.
\tag{2}
\]

The complete degree is consequently independent of the cluster subdivision:

\[
\boxed{d_1+d_2=-3p.}
\tag{3}
\]

Internal train residues are taken on fixed small deviation tori. These preserve (3), including any prescribed residues of bounded spectator trains. The full density cancels overlap poles before a bound is applied on the true cycles. Equivalently, its reduced rational numerator has the degree constraint (3), which extends algebraically to the removable loci. No estimate of the first determinant alone at an overlap is substituted for the complete product.

## An elementary gap-sector criterion

Here is a direct passage from (3) to joint integrability. On any ordering sector, arrange the $k$ real free coordinates together with the fixed point zero. Let $d_1,\ldots,d_k\geq0$ be the gaps between adjacent ordered points. Each coordinate difference is a sum of consecutive gaps, up to sign.

Write the reduced rational factor as a polynomial numerator divided by its true linear denominator factors. Their moduli are comparable to $1+\sum_{i\in I}d_i$ for consecutive index sets $I$. Set $u_i=1+d_i$ and split further into the finitely many sectors

\[
u_{\pi(1)}\geq\cdots\geq u_{\pi(k)}\geq1.
\tag{4}
\]

On such a sector, each denominator is comparable to the largest $u_i$ in its index set. Expand the numerator polynomial into gap monomials and bound each by the corresponding monomial in $u_i$.

Scale any prefix of $j$ largest gaps by a common large $R$, keeping their positive ratios generic and the other gaps bounded. Cutting these $j$ gaps produces $j+1$ clusters of coordinates. Exactly one contains the fixed point zero, while each of the other $j$ contains at least one free train. If $p_j$ is the number of physical rows in those moving clusters, then $p_j\geq j$. The cluster estimate (3) implies

\[
\deg_{\{\pi(1),\ldots,\pi(j)\}}(\text{numerator})
-\deg_{\{\pi(1),\ldots,\pi(j)\}}(\text{denominator})
\leq-3p_j\leq-3j.
\tag{5}
\]

These are polynomial degree bounds: a nonzero leading polynomial cannot vanish on the entire open cone of generic positive gap ratios. Thus every numerator monomial obeys the same bounds after subtracting the denominator degrees assigned by (4).

For such a quotient monomial, call its ordered exponents $\beta_1,\ldots,\beta_k$. Equation (5) says

\[
\sum_{i=1}^j\beta_i\leq-3j\qquad(1\leq j\leq k).
\tag{6}
\]

Set $u_{\pi(j)}=r_jr_{j+1}\cdots r_k$, with $r_j\geq1$. The Jacobian is $\prod_jr_j^{j-1}$. Its integral is bounded by a product of convergent integrals

\[
\prod_{j=1}^k\int_1^\infty
r_j^{\sum_{i=1}^j\beta_i+j-1}\,dr_j,
\tag{7}
\]

since each exponent is at most $-2j-1$. There are finitely many monomials, ordering sectors and gap sectors. This proves absolute integrability. It also handles different scales of relative separation, rather than only a common translation with fixed gaps.

## Fixed-order theorem and consequence

For every fixed bare chamber leaf $\mathcal P$, there is a finite constant, locally bounded in $t,\kappa$ and uniform on its prescribed compact spectator cycles, such that

\[
\boxed{
\int_{\text{free root cycles}}
|\mathcal F_{\mathcal P}(v;q)|
\prod_{\alpha\ {m free}}|dv_\alpha|<\infty.
}
\tag{8}
\]

For pair detours, split each contour into its bounded arc and its unbounded vertical pieces. Arc variables are compact spectators with finite total arc length, and the same proof applies to every remaining collection of unbounded roots. Compact source and anchor integrations may then be included by the uniform fixed-cycle bound.

Counting differentiation is controlled on a fixed counting circle. The physical spatial difference is a finite sum of nonnegative generating separations, and time subtraction is another finite linear operation. Hence (8) holds for the complete spin mark and the finite spatial-test expression as well.

The earlier grouped-cutoff expression therefore equals its absolutely convergent leaf integrals at fixed original order. Row cutoff order and finite history summation can be interchanged there. A local anchor deletion retains this property for its induced lower-order density, because it is the exact image of a compact contour operation on such a leaf. Relabelling its surviving free rows does not retain an artificial cutoff-order dependence.

There is a useful direct extension for [free-spectator source transport](rational-free-spectator-transport.md). A distinguished top-gap decorated train may be kept on a compact root circle $|v|<c<1/2$, while every unbounded spectator remains ordinary with top on $\Re V=1/2$. All possible moving/compact root collisions then have the form $v=V+$ integer and stay off the cycles. In the cluster proof, every moving row still belongs to the ordinary common second kernel; the compact decorated rows only enter the bounded spectator minors. Thus (1)–(7) are unchanged, and absolute integrability is uniform over the compact decorated-root and source cycles. This justifies integrating that transport identity over the full ordinary spectator lines. It does not put the decorated train itself on an unbounded common line: its new overlap poles can lie on such lines and require a separate prescription.

The constant in (8) can depend strongly on order, source radii, anchor separations, train lengths, $M$ and $t$. No Gaussian order majorant for the separated leaf family is supplied. In particular, the original infinite series cannot be replaced by an independently absolutely summed train/anchor series using (8) alone. The physical finite-window truncation remains the justified way to apply the result at growing time.

This theorem removes one part of the [anchor-history averaging obstruction](rational-anchor-history-multiplicity.md): row-label chronology is immaterial for the covered bare-leaf deletion images. Removed-source circle ranks, marker references, compatibility restrictions and kernel insertions remain. Their transport or integrated cancellation is still needed for a canonical lower-order recurrence.
