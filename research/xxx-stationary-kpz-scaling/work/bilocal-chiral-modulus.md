# A quantitative chiral modulus for the bilocal area

Date: 2026-11-15. Status: analytic generator estimate and actual-flow modulus, not independently reviewed. No numerical computation was performed.

The translation-covariant bilocal area has a quantitative chiral-time modulus stronger than the qualitative Euler comparison previously available for this source. For every $1<p<2$ its actual chiral derivative satisfies

\[
\boxed{\|B\mathcal Y_N(f)\|_p\leq C_{p,f,\psi}N^{-1}\sqrt{\log(e+N)}.}
\tag{1}
\]

Interpolation with its uniformly bounded high moments gives an $L^2$ Abel-filter error with an exponent arbitrarily close to one. The proof uses a centered cutoff of the chiral current: cutting its amplitude without restoring its conditional means would lose the three-site orthogonality needed for (1).

## The bilocal source and the centered current

Use unit clocks and the selected stationary chiral flow. For a real $f\in C_c^\infty(\mathbb R)$ and a real even $\psi\in C_c^\infty(\mathbb R)$, set

\[
K_{ij}=\frac{f(i/N)+f(j/N)}2\psi((j-i)/N),\quad i<j,
\qquad K_{ji}=-K_{ij},\quad K_{ii}=0,
\]

\[
Y[K]=\sum_{i<j}K_{ij}n_i\times n_j,
\qquad \mathcal Y_N(f)=-\frac6N Y[K].
\tag{2}
\]

These are the kernels and sources of [the area contact calculation](area-spin-contact.md). All sums have finite support for each $N$. Constants below may depend on $f,\psi$ and fixed moment exponents. Either the ordinary vector $L^p$ norm or its fixed rotation-normalized version can be used; this changes only constants.

For the left bond, put

\[
d_k=1+n_{k-1}\cdot n_k,
\quad a_k=\frac{n_{k-1}+n_k}{d_k},
\quad q_k=a_k-n_{k-1}-n_k.
\tag{3}
\]

The actual equation is $Bn_j=a_j-a_{j+1}$. Conditional on either endpoint, the other endpoint is uniform on the sphere. The conditional component of $a_k$ parallel to the fixed spin is exactly that spin, while its perpendicular mean is zero. Therefore

\[
\boxed{\mathbb E[q_k\mid n_{k-1}]=\mathbb E[q_k\mid n_k]=0.}
\tag{4}
\]

In particular,

\[
Bn_j=n_{j-1}-n_{j+1}+q_j-q_{j+1}.
\tag{5}
\]

This identity splits the source algebraically. The first two terms in (5) are not asserted to define a separate sphere-valued flow.

## The exact bilocal derivative

For an arbitrary finite-support antisymmetric $K$, define

\[
K^{\mathrm{tr}}_{ij}
=K_{i+1,j}-K_{i-1,j}+K_{i,j+1}-K_{i,j-1},
\qquad
\Delta K_{kl}=K_{k-1,l}-K_{k,l}.
\tag{6}
\]

Differentiating the finite sum (2) and collecting the contribution of each bond gives

\[
\boxed{
BY[K]=Y[K^{\mathrm{tr}}]
-\sum_k\sum_{l\notin\{k-1,k\}}
\Delta K_{kl}\,q_k\times n_l.
}
\tag{7}
\]

For example, before the decomposition (3), the bond contribution is $-\Delta K_{kl}a_k\times n_l$. The internal pair contributes $-K_{k-1,k}a_k\times(n_{k-1}+n_k)=0$. The same vanishing holds with $q_k$ in place of $a_k$, since $q_k$ is parallel to the endpoint sum. The linear part of (5) acting on both members of a pair yields precisely the four shifts in (6). This proves (7), including its sign and diagonal terms.

For the kernels in (2),

\[
\sum_{i<j}|K^{\mathrm{tr}}_{ij}|^2\leq C,
\qquad
\sum_{k,l\notin\{k-1,k\}}|\Delta K_{kl}|^2\leq C.
\tag{8}
\]

Indeed there are $O(N^2)$ entries, each of size $O(N^{-1})$. The second statement follows because the two entries in $\Delta K_{kl}$ lie on the same side of the diagonal. In the first statement, the adjacent-pair case deserves attention: $K^{\mathrm{tr}}_{i,i+1}=K_{i,i+2}-K_{i-1,i+1}$, so the two diagonal zeroes do not leave an order-one jump. The remaining entries are ordinary smooth finite differences.

At each $k$, write

\[
H_{N,k}=\sqrt N\sum_{l\notin\{k-1,k\}}\Delta K_{kl}n_l.
\tag{9}
\]

Only $O(N)$ rows occur. The vector $H_{N,k}$ is independent of the bond $(n_{k-1},n_k)$, and

\[
\sup_{N,k}\|H_{N,k}\|_r\leq C_r\qquad(r<\infty).
\tag{10}
\]

This follows from the subgaussian moment bound for sums of independent bounded centered spins and $N\sum_l|\Delta K_{kl}|^2\leq C$.

## A cutoff preserving endpoint centering

For $R\geq1$, define

\[
\boxed{
q_k^{\leq R}
=a_k\mathbf1_{\{|a_k|\leq R\}}
-(1-R^{-2})(n_{k-1}+n_k).
}
\tag{11}
\]

Since $|a_k|^2=2/d_k$ and $d_k$ is uniform on $[0,2]$, one has $\mathbb P(|a_k|>R)=R^{-2}$. Conditional on either fixed endpoint,

\[
\mathbb E[a_k\mathbf1_{\{|a_k|\leq R\}}\mid n_{k-1}]
=(1-R^{-2})n_{k-1},
\]

and similarly at the other endpoint. Thus $q_k^{\leq R}$ retains (4). Its low and high parts satisfy

\[
\boxed{
\|q_k^{\leq R}\|_2\leq C\sqrt{\log(e+R)},
\qquad
\|q_k-q_k^{\leq R}\|_p\leq C_pR^{1-2/p},
\quad1<p<2.
}
\tag{12}
\]

For the first bound integrate the truncated second moment of the displayed $R^{-2}$ tail and add the bounded spin sum. For the second, use

\[
q_k-q_k^{\leq R}
=a_k\mathbf1_{\{|a_k|>R\}}-R^{-2}(n_{k-1}+n_k),
\]

and $\mathbb E[|a_k|^p\mathbf1_{\{|a_k|>R\}}]=2R^{p-2}/(2-p)$.

Every vector $q_k^{\leq R}\times n_l$ with $l\notin\{k-1,k\}$ is centered on averaging any one of its three spins. Terms on different unordered triples are consequently orthogonal. A fixed triple contains at most two adjacent bonds, so its bounded multiplicity costs only an absolute factor. Equations (8) and (12) give

\[
\left\|\frac6N\sum_{k,l\notin\{k-1,k\}}
\Delta K_{kl}q_k^{\leq R}\times n_l\right\|_2
\leq C N^{-1}\sqrt{\log(e+R)}.
\tag{13}
\]

For the high part, group by $k$, use (9), and use the exact independence in (10). The triangle inequality over its $O(N)$ rows yields

\[
\left\|\frac6{N^{3/2}}\sum_k
(q_k-q_k^{\leq R})\times H_{N,k}\right\|_p
\leq C_pN^{-1/2}R^{1-2/p}.
\tag{14}
\]

The quadratic term in (7), after multiplication by $6/N$, has $L^2$ norm at most $C/N$ by pair orthogonality and (8). Therefore

\[
\|B\mathcal Y_N(f)\|_p
\leq C_p\left[N^{-1}\sqrt{\log(e+R)}
+N^{-1/2}R^{1-2/p}\right].
\tag{15}
\]

Taking $R=N^{p/[2(2-p)]}$ proves (1). This cutoff is only used to estimate the original derivative; it does not modify the dynamics or the source.

## Uniform moment and actual time modulus

For every fixed $r<\infty$,

\[
\sup_N\|\mathcal Y_N(f)\|_r\leq C_r.
\tag{16}
\]

Here is one direct proof of the needed quadratic moment bound. Randomly divide the finite set of spin labels into two independent classes. Each unordered pair crosses the partition with probability $1/2$, so the original quadratic sum is twice the partition average of its crossing part. For a fixed partition, first condition on the spins in one class and apply the bounded-spin subgaussian moment estimate to the linear sum over the other class. Minkowski's inequality for the resulting squared coefficient sum, followed by the same linear estimate in the first class, bounds its $L^r$ norm by $C_r(\sum_{i<j}|K_{ij}|^2)^{1/2}$. Jensen's inequality removes the partition average. In (2) this last squared sum is $O(N^2)$, giving (16). The same argument gives $\|N^{-1}Y[K^{\mathrm{tr}}]\|_r=O_r(N^{-1})$.

The local path equation and stationarity make (7) an actual $L^p$ generator identity. More explicitly, the source is a smooth bounded finite cylinder and its path derivative belongs to $L^p$ by (15). Integrating its pathwise derivative, then using stationarity and Minkowski, gives the Bochner identity

\[
G_B(t)\mathcal Y_N-\mathcal Y_N
=\int_0^tG_B(s)B\mathcal Y_N\,ds
\quad\text{in }L^p.
\tag{17}
\]

Strong continuity identifies its derivative at zero. Thus

\[
\|G_B(t)\mathcal Y_N-\mathcal Y_N\|_p
\leq C_p|t|N^{-1}\sqrt{\log(e+N)}.
\tag{18}
\]

For fixed $1<p<2<q<\infty$, put

\[
\alpha=\frac{p(q-2)}{2(q-p)},
\qquad
\frac12=\frac\alpha p+\frac{1-\alpha}q.
\tag{19}
\]

Stationarity and (16) bound the same increment in $L^q$ uniformly in $t,N$. Interpolating proves

\[
\boxed{
\|G_B(t)\mathcal Y_N-\mathcal Y_N\|_2
\leq C_{p,q}\min\left\{1,
\left(\frac{|t|\sqrt{\log(e+N)}}N\right)^\alpha\right\}.
}
\tag{20}
\]

The exponent $\alpha$ can be made arbitrarily close to one by choosing fixed $p$ sufficiently close to two and fixed $q$ sufficiently large. No moment exponent grows with $N$.

Finally let $Q_\eta^B=\eta\int_0^\infty e^{-\eta t}G_B(t)\,dt$. Integrating (20), and using $\int_0^\infty e^{-u}u^\alpha du<\infty$, gives

\[
\boxed{
\|Q_\eta^B\mathcal Y_N-\mathcal Y_N\|_2
\leq C_{p,q}\min\left\{1,
(N\eta)^{-\alpha}[\log(e+N)]^{\alpha/2}\right\}.
}
\tag{21}
\]

For example $p=8/5$, $q=8$ gives $\alpha=3/4$. On the actual filter $\eta=N^{-1/4}$,

\[
\boxed{
\|Q_{N^{-1/4}}^B\mathcal Y_N-\mathcal Y_N\|_2
\leq C N^{-9/16}[\log(e+N)]^{3/8}.
}
\tag{22}
\]

This quantitative source estimate complements [the filtered area graph theorem](filtered-bilocal-area.md). It does not improve the full $A$-force to order $N^{-3/2}$. Its usefulness for the weak cubic contact comes from pairing the small source error with a radial cutoff of $AZ_N$, and then estimating that cutoff's removed tail in dual $L^p$ spaces; such a pairing does not differentiate a singular mixed $A/B$ generator expression.
