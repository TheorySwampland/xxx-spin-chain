# Finite rational train partition sum

Date: 2026-11-15. Status: exact fixed-order partition formula, not independently reviewed. No numerical calculation was performed. The source-dependent weight remains joint and complex; no independent-train interpretation is used.

The [history bijection](rational-anchor-history-multiplicity.md) and [fixed-order absolute integrability](rational-chamber-absolute-integrability.md) turn the terminating chamber recursion into a closed partition sum. Row labels and cutoff chronology disappear from this formula. The source contours, source-anchor choices and their joint weights remain explicit.

## Unnormalized source

Fix original order $n\geq1$, generating separation $m\geq0$, finite time, and counting parameter near one. For a sector with $\ell+r=n$, use

\[
q=(a_1,\ldots,a_\ell,b_1,\ldots,b_r),
\qquad z=(a,1+b).
\]

Let $\mathcal I_{\kappa;\ell,r}(w;q;m,t)$ be the complete original row/source density, including both determinants, rational dressing, counting prefactor and phases, but excluding the occupation/factorial factor $1/[2^n(n!)^2]$. Include no source-sector binomial coefficient in this density. By the row-pair factorization,

\[
\mathcal I_{\kappa;\ell,r}(w;q;m,t)
=\prod_{i<j}\frac{(w_i-w_j)^2}{(w_i-w_j)^2-1}
\mathcal H_{\kappa;\ell,r}(w;q;m,t).
\tag{1}
\]

The quotient is symmetric in physical rows and holomorphic across their pure collision divisors. It retains the complete dependence on the sources; it is not a product of one-train functions.

Choose distinct compact source radii as in the vertical chamber. Use the common upward line $V_0=\{\Re v=1/2\}$. Around each $q_j-1$, choose a small positive loop $A_j^-$, with radius smaller than the fixed source separations. All root loops may be fixed before the finite partition sum. For a root variable $v_\alpha$, define the signed contour operation

\[
\mathcal T_\alpha(q)
=\int_{V_0}\frac{dv_\alpha}{2\pi i}
-\sum_{j=1}^{n}\oint_{A_j^-}\frac{dv_\alpha}{2\pi i}.
\tag{2}
\]

It acts on the complete joint integrand. In particular, source-anchor residues have not been replaced by bare lower-order coefficients.

## Closed coefficient formula

For an ordered composition $s_1+\cdots+s_k=n$, with every $s_\alpha\geq1$, set

\[
w_{\alpha,j}=v_\alpha-j,\qquad 0\leq j<s_\alpha,
\qquad
D_s(v)=\det_{1\leq\alpha,\beta\leq k}
\frac1{v_\alpha-v_\beta+s_\beta}.
\tag{3}
\]

Then the actual compact coefficient is exactly

\[
\boxed{
\begin{aligned}
Q_n(\kappa;m,t)
={}&\frac1{2^n}
\sum_{\ell+r=n}\frac1{\ell!r!}
\oint\frac{d^\ell a\,d^r b}{(2\pi i)^n}
\sum_{k=1}^{n}\frac1{k!}
\sum_{\substack{s_1,\ldots,s_k\geq1\\s_1+\cdots+s_k=n}}\\
&\quad\times
\left[\prod_{\alpha=1}^{k}\mathcal T_\alpha(q)\right]
\left\{
D_s(v)\,
\mathcal H_{\kappa;\ell,r}(w_s(v);q;m,t)
\right\}.
\end{aligned}}
\tag{4}
\]

Each root integral and every source/anchor combination in (4) is absolutely convergent at the fixed order and prescribed radii. Equal source radii within a family can be restored after the complete finite sum is recombined. The zero-order term remains $Q_0=\kappa^m$.

To prove (4), start with the exact first-stage chamber recursion. Its terminal data are unordered collections of ordered labelled trains, each with a free or specified old-source-anchor tag. Every such datum has exactly one history. Lower attachments have positive coefficient, while each old anchor has negative coefficient. The complete ordered train residue is $D_s(v)\mathcal H(w_s(v);q)$, including the internal $1/s_\alpha$ factors already contained in the Cauchy determinant.

For one ordered composition of $n$, assigning all $n$ row labels to its ordered blocks has $n!$ possibilities. Listing the blocks in all orders counts each unordered labelled terminal datum $k!$ times, including when some lengths coincide: the blocks contain different row labels. Thus the row sum contributes $n!/k!$ times the ordered-composition sum. Absolute integrability permits row-variable renaming and cutoff reordering within each fixed leaf, so their common integrand and contour operation depend only on the lengths and tags. Summing the free/anchor tags gives precisely the product (2).

Finally, the original source-sector multiplicity and normalization combine with the row count as

\[
\frac1{2^n(n!)^2}\binom nr\,n!
=\frac1{2^n\ell!r!},
\tag{5}
\]

which is the coefficient in (4). There is no additional train factorial, sign or unlabeled-source multiplicity.

## Source operation and centered form

The counting Hessian, finite spatial difference and time subtraction may be applied directly to the complete source on the right of (4). The root contour operations and universal determinant are independent of $\kappa,m,t$. Alternatively, the finite spatial-test polynomial may be inserted before forming the partition sum.

Each free root in (2) may subsequently undergo the established centered-train deformation: lengths at least three retain their new $b+1$ anchors, length one is already centered, and length two uses the complete left detour or its equivalent right-band correction. These are operations on (4), not reasons to remove either old or new anchors. In particular, centering does not turn the signed product (2) into the free line alone.

The formula applies to the finite physical window without changing its exponential error, since every sum in that window is finite. If it is used inside the full normally convergent source, the original order-$n$ grouping is retained. The fixed-order absolute-integrability theorem does not bound the sum of absolute values of all partition terms uniformly in $n$ or $t$.

Equation (4) removes labelled history bookkeeping from the actual finite source. Its remaining difficulty is the joint integrated weight $\mathcal H$, including the signed anchor operation, source-rank transport and interactions between decorated trains after a deletion. No large-time dominance, limiting particle law or stationary KPZ profile is inferred.
