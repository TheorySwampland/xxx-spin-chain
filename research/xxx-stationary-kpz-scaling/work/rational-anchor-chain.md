# Consecutive shifted-source anchor chain

Date: 2026-11-15. Status: exact local meromorphic recurrence and complete-train formula, not independently reviewed. No numerical simulation or quadrature was performed. The contour equivalence needed to use this recurrence as a resummation remains open.

The [single shifted-source anchor](rational-shifted-source-anchor.md) shortens a train and modifies one or two rows of its second determinant. Those modifications must be propagated at later anchors. For a consecutive sequence on the same train, they are exactly Schur elimination of nodes in a discrete second-difference matrix. This gives a closed decorated-kernel recurrence. For a complete train, the resulting repeated residue is an explicit scalar insertion into the shorter ordinary train density.

## Decorated train kernel

Let the current physical train have length $L\geq1$, bottom $u$ and top $v=u+L-1$. Suppose $h\geq0$ previous anchors have been removed consecutively from its top. Its second-kernel node list is

\[
X_{L,h}=(u-1,u,\ldots,v-1,v+h,v+h+1).
\tag{1}
\]

It has $L+2$ nodes. The gap from $v-1$ to $v+h$ has length $h+1$; every other gap has length one. The $L$ interior nodes are assigned in increasing order to the $L$ physical row labels. Thus the final kernel row is centered at the spectral node $v+h$, although its physical row coordinate is $v$.

For a node list $x_0,\ldots,x_{L+1}$ with gaps $d_j=x_j-x_{j-1}$, define the rectangular half-Laplacian

\[
(D_X f)_j=\frac12\left[
\frac{f(x_{j+1})-f(x_j)}{d_{j+1}}
-\frac{f(x_j)-f(x_{j-1})}{d_j}\right],
\qquad 1\leq j\leq L.
\tag{2}
\]

Apply it to the Cauchy columns $f_q(x)=1/(x-q)$. At $h=0$ every gap is one and $D_X f_q=g(w-q)$, the original second kernel. Other trains keep their current kernel rows. The original scalar source dressing, first determinant and physical phases still use the physical row coordinates; they are not moved to the spectral nodes in (1).

At $h=1$, the final two rows, when present, are precisely

\[
g(v-1-q)+\tfrac12g(v-q),\qquad
g(v+1-q)+\tfrac12g(v-q).
\tag{3}
\]

For $L=1$, only the second row in (3) remains. This recovers the actual one-anchor insertion, including the contribution of the pole at $b-1$.

## One further anchor

Assume $L\geq2$ and let the current top approach an original shifted source, $v=b+1$. The node $x_*=v-1$ approaches the common source coordinate $b$. For generic spectator variables, it is the only Cauchy node colliding with that source. Its diagonal coefficient in (2) is

\[
D_{*,*}=-\frac12\left(1+\frac1{h+1}\right)
=-\frac{h+2}{2(h+1)}.
\tag{4}
\]

Place this train last and the removed source column last. Its node $x_*$ indexes the penultimate kernel row, so the cofactor sign is negative. The residue of the selected column therefore gives the positive scalar

\[
c_h=\frac{h+2}{2(h+1)}
\tag{5}
\]

times the determinant obtained by Schur elimination of node $x_*$. Explicitly, subtract the pivot row with the coefficients needed to cancel the singular column in every other row, then delete that row and column. The Schur complement joins the gaps $1$ and $h+1$ into a gap $h+2$: series conductances $1/2$ and $1/[2(h+1)]$ combine to $1/[2(h+2)]$. Hence the resulting rectangular matrix is exactly $D_{X_{L-1,h+1}}$, with new physical top $v-1=b$ and unchanged bottom.

The first determinant and the scalar dressing undergo the same source deletion as in the single-anchor theorem; that calculation is independent of the second-kernel entries. Its scalar factor is $-1$, before occupation/factorial normalization. Consequently, at current total order $n$,

\[
\boxed{
\operatorname*{Res}_{v=b+1}\mathcal I_{n;L,h}
=-\frac{h+2}{4n^2(h+1)}
\mathcal I_{n-1;L-1,h+1}.
}
\tag{6}
\]

Here $\mathcal I$ is the complete normalized density with the stated decorated kernel. Other train rows and source variables remain unchanged. The source operation also cancels the top physical row phase against the removed source phase and leaves the same counting prefactor $\kappa^{m-\ell}$. Thus (6) commutes with the full counting Hessian, spatial difference and time subtraction.

For a sequence of $h$ such removals, starting at total order $n$ and an undecorated train, the accumulated scalar is

\[
\boxed{
\frac{(-1)^h(h+1)}{4^h}
\left[\frac{(n-h)!}{n!}\right]^2.
}
\tag{7}
\]

At every step the train must still have at least two rows before removal. At least $h$ shifted sources are required. Equation (7) multiplies the final decorated density, not the ordinary shorter density.

## Complete-train scalar formula

For a complete train initially of length and order $s$, let $1\leq h\leq s-1$, $L=s-h$, and let $v$ be the final physical top. Denote the remaining common-source polynomial by

\[
P_q(x)=\prod_{j=1}^{L}(x-q_j).
\]

The ordered chain residue simplifies further:

\[
\boxed{
\mathcal A_h\mathcal I_s
=\frac{(-1)^h(s+1)}
{4^h(s-h+1)h!(h+1)!}
\frac{P_q(v)P_q(v+1)}
{P_q(v+h)P_q(v+h+1)}
\mathcal I_{s-h}^{\rm ordinary}.
}
\tag{8}
\]

The operator $\mathcal A_h$ means the specified successive residues, including their source deletions and inherited variable renamings. It does not mean simultaneous residues on the original small source circles.

One proof evaluates the decorated second determinant. For any distinct node list $X$ of size $L+2$ and monic $P_q$ of degree $L$, complementary minors and Cauchy interpolation give

\[
\det[D_X f_{q_j}]
=\frac{(-1)^{L(L-1)/2}}{2^L\prod_{j=1}^{L+1}d_j}
\frac{\Delta(q)\Delta(X)}{\prod_{x\in X}P_q(x)}.
\tag{9}
\]

Indeed, $D_X$ has kernel spanned by $1,x$. Deleting its first two columns leaves determinant $2^{-L}/\prod_{j=2}^{L+1}d_j$, while the complementary kernel minor is $d_1$. The remaining interpolation determinant is the same two-moment collapse as in [the one-train product proof](rational-train-dressed-determinant.md), which requires only distinct nodes, not equal spacing. This proves (9).

Relative to the ordinary length-$L$ node list, (1) changes only its last two nodes from $(v,v+1)$ to $(v+h,v+h+1)$. Therefore its Vandermonde ratio is

\[
\frac{\Delta(X_{L,h})}{\Delta(X_{L,0})}
=\prod_{j=1}^{L}\frac{(j+h)(j+h+1)}{j(j+1)}
=\frac{(L+h)!(L+h+1)!}{h!(h+1)!L!(L+1)!}.
\tag{10}
\]

The gap product in (9) is $h+1$. Combining (7), (9), and (10) with $n=s=L+h$ yields (8). At $h=1$, it is exactly the established factor

\[
-\frac{s+1}{8s}\frac{P_q(v)}{P_q(v+2)}.
\]

Alternatively, iterate that complete-train one-anchor formula as a meromorphic identity. The deleted source coordinates form an ordered unit-spaced ladder under the successive substitutions. Their mutual factors multiply to $2^h/[h!(h+1)!]$, while the remaining-source factors telescope to the polynomial ratio in (8). This gives the same result without treating the modified kernel as bare at an intermediate step.

## Contour and closure limitation

The recurrence is exact on the specified local anchor sequence. After a source deletion, the remaining root carries the deleted source circle and any other anchor references to that variable. The separate [complete-train transport theorem](rational-anchor-contour-transport.md) now enlarges that inner circle to the standard row circle after the remaining source integrations, for a complete train without extra deleted-source factors. Its rational insertion is retained. General interacting anchor histories still require their own contour continuation.

The decorated kernel also changes row-collision structure. The original double-alternant train-selection theorem cannot be reapplied to a modified row as though it were the common bare kernel. Formula (6) concerns the prescribed train and its next source anchor; it does not prove closure under arbitrary new train joins or all contour histories. The [history multiplicity theorem](rational-anchor-history-multiplicity.md) separately keeps induced-cycle averages and distinguished-anchor counting.

Thus (7)–(8) sum the algebra of one consecutive anchor chain, with every kernel update retained. Summing all physical anchor families still requires their actual contour transport, compatible history selection and source integration. No large-time estimate or KPZ limit follows from the local recurrence alone.
