# Microscopic propagation jet

Date: 2026-11-15. Status: an exact microscopic leading-propagation coefficient at every distance, and the complete quartic-time profile, not independently reviewed. A finite integer Pauli-algebra calculation was used to discover the contraction identity below; the proof is analytical. No numerical simulation or quadrature was performed.

Use the authoritative infinite-temperature trace, Hamiltonian, and time convention:

\[
F(m,t)=4C(m,t)=\tau\!\left(\alpha_t(\sigma_m^z)\sigma_0^z\right),
\qquad
\delta A=i[H,A],
\qquad
D=2\delta.
\]

Every coefficient below is a finite local commutator coefficient, so the thermodynamic limit has already been fixed as in [the physical jet criterion](rational-source-jet-criterion.md).

## Result

For every integer $m\geq1$,

\[
\boxed{
\partial_t^kF(m,0)=0\quad(k<2m),
\qquad
[t^{2m}]F(m,t)=\frac{1}{4^m(m!)^2}.
}
\tag{1}
\]

Reflection gives the same statement at $-m$. Time evenness gives the remainder form

\[
F(m,t)=\frac{t^{2m}}{4^m(m!)^2}+O(t^{2m+2}).
\tag{2}
\]

The complete profile through order four is

\[
\boxed{
\begin{aligned}
F(0,t)&=1-\frac{t^2}{2}+\frac{11t^4}{96}+O(t^6),\\
F(\pm1,t)&=\frac{t^2}{4}-\frac{7t^4}{96}+O(t^6),\\
F(\pm2,t)&=\frac{t^4}{64}+O(t^6),\\
F(m,t)&=O(t^6),\qquad |m|\geq3.
\end{aligned}
}
\tag{3}
\]

Equation (1) evaluates one coefficient at every separation; it does not evaluate every time coefficient at a fixed separation. These are physical targets for the compact rational candidate. No equality between that candidate and the microscopic source is inferred here.

## Minimal support history

Tensor products of $I,\sigma^x,\sigma^y,\sigma^z$ form an orthonormal basis for the normalized trace inner product. The derivation $D$ has real integer matrix entries in this basis. A nonzero bond action changes the number of occupied sites by exactly one:

* If precisely one site of the bond carries a Pauli matrix, a nonzero commutator adds a Pauli matrix at the other site.
* If both sites carry different Pauli matrices, a nonzero commutator removes one of them.
* If both sites are empty, or carry the same Pauli matrix, the commutator vanishes.

These statements follow directly from $\sigma^a\sigma^b=\delta_{ab}I+i\epsilon_{abc}\sigma^c$ and $h=\sum_a\sigma^a\otimes\sigma^a/4$.

Consider a term in $D^k\sigma_0^z$ that ends at the single-site string $\sigma_m^z$, with $m>0$. Its support history starts and ends with one occupied site, so it has the same number of additions and removals. To reach site $m$ by nearest-neighbor actions, it must introduce each of $1,\ldots,m$. Thus it has at least $m$ additions and $m$ removals, proving the first part of (1).

At order $k=2m$, every site $1,\ldots,m$ is introduced exactly once, no site outside $[0,m]$ is introduced, and each of $0,\ldots,m-1$ is removed exactly once. No removed site can return. The occupied set must remain an interval: if a removal split it into two nonempty components, the left component could never disappear, because its last occupied site would have no occupied neighbor with which to undergo a removal. A right-end removal is also impossible: it either destroys site $m$, or removes the only route to a site farther right that has not yet been introduced. Consequently every addition grows the interval at its right end, and every removal shrinks it at its left end.

Write $G$ for growth and $R$ for removal. The support size minus one starts and ends at zero, increases by one under $G$, and decreases by one under $R$, while remaining nonnegative. The minimal histories are therefore exactly the Dyck words with $m$ letters of each type. The local Pauli contractions can vanish for an individual color choice, but the following tensor maps retain every color and sign.

## Pauli contraction

Let $V$ have basis $|x\rangle,|y\rangle,|z\rangle$. On an occupied interval, the relevant components of the bond derivation are

\[
G|s\rangle
=\sum_{a,b}\epsilon_{sab}|b,a\rangle,
\qquad
R|p,q\rangle
=-\sum_r\epsilon_{pqr}|r\rangle.
\tag{4}
\]

Here $G$ acts on the rightmost tensor factor and appends a factor; $R$ contracts the two leftmost factors. The discarded right-removal component is excluded by the minimal support argument, not by an approximation.

The maps obey three exact identities:

\[
RG=2I\quad\text{on }V,
\qquad
RG^2=G\quad\text{on }V,
\tag{5}
\]

and $R$ commutes with $G$ on every string of length at least three because their inputs are disjoint tensor factors. The second identity in (5), which is the nontrivial contraction, is

\[
-\sum_{a,b,c}
\epsilon_{sab}\epsilon_{aqc}\epsilon_{bcr}
=\epsilon_{sqr}.
\tag{6}
\]

It follows from

\[
\sum_b\epsilon_{sab}\epsilon_{bcr}
=\delta_{sc}\delta_{ar}-\delta_{sr}\delta_{ac}.
\]

Call a Dyck word primitive when it returns to height zero only at its end. Within a primitive word, every adjacent chronological pair $RG$ has height at least two before the $R$. Its support then has at least three sites, so this pair can be exchanged with $GR$ without changing the tensor map. Repeated exchanges move every $G$ to the beginning. Thus every primitive word of semilength $r$ has the map $R^rG^r$ on $V$.

For $r\geq2$, the commutation relation and $RG^2=G$ give $RG^r=G^{r-1}$ on $V$. Repeated contraction therefore gives

\[
R^rG^r=RG=2I.
\tag{7}
\]

A general Dyck word decomposes uniquely into primitive excursions. If it has $e$ excursions, its map on the initial Pauli label is $2^eI$. In particular, its contribution to the final $z$ coefficient is positive and equals $2^e$; no unsigned path count has been substituted for a signed commutator sum.

## Weighted Dyck sum

Let $C(z)=\sum_{r\geq0}C_rz^r$ be the Catalan generating series. Primitive Dyck words of semilength $r\geq1$ are counted by $C_{r-1}$, and each has weight two by (7). Arbitrary concatenations consequently have weighted generating function

\[
\sum_{m\geq0}W_mz^m
=\frac{1}{1-2zC(z)}
=\frac{1}{\sqrt{1-4z}},
\qquad
W_m=\binom{2m}{m}.
\tag{8}
\]

All minimal commutator histories were retained, so

\[
\tau\!\left((D^{2m}\sigma_0^z)\sigma_m^z\right)
=\binom{2m}{m}.
\tag{9}
\]

Since $D=2\delta$, division by $2^{2m}(2m)!$ proves the second part of (1). This calculation explains why the leading coefficient agrees with that of the free-fermion Bessel expression $J_m(t)^2$: the equality here is only for the first coefficient that can reach distance $m$, and is not a free-fermion reduction of the interacting XXX dynamics.

## Quartic local algebra

An explicit second commutator gives all entries of (3) without expanding a fourth commutator. For an ordered three-site interval $(a,b,c)$ and $r=x,y$, put

\[
U_r(a,b,c)=\sigma_a^r\sigma_b^r\sigma_c^z,
\quad
V_r(a,b,c)=\sigma_a^r\sigma_b^z\sigma_c^r,
\quad
W_r(a,b,c)=\sigma_a^z\sigma_b^r\sigma_c^r.
\]

Then

\[
\begin{aligned}
D^2\sigma_0^z={}&
2\sigma_{-1}^z-4\sigma_0^z+2\sigma_1^z\\
&+\sum_{r=x,y}(V_r-W_r)(-2,-1,0)\\
&+\sum_{r=x,y}(U_r-2V_r+W_r)(-1,0,1)\\
&+\sum_{r=x,y}(V_r-U_r)(0,1,2).
\end{aligned}
\tag{10}
\]

The derivation is skew-adjoint for the trace inner product. Hence, with $T_m$ denoting lattice translation,

\[
\partial_t^4F(m,0)
=\tau\!\left((\delta^2\sigma_m^z)(\delta^2\sigma_0^z)\right)
=\frac1{16}\left\langle T_mD^2\sigma_0^z,D^2\sigma_0^z\right\rangle.
\tag{11}
\]

Pauli orthonormality makes the remaining contraction finite and explicit:

| $m$ | One-site contribution | Three-site contribution | Total |
| --- | ---: | ---: | ---: |
| $0$ | $24$ | $20$ | $44$ |
| $1$ | $-16$ | $-12$ | $-28$ |
| $2$ | $4$ | $2$ | $6$ |
| $m\geq3$ | $0$ | $0$ | $0$ |

For example, the two overlapping three-site intervals at $m=1$ each give $-3$ for each $r=x,y$, while the single overlapping interval at $m=2$ gives $1$ for each $r$. Division by $16\cdot4!$ gives the quartic coefficients in (3). The previously established quadratic coefficients give its remaining entries. The quartic conservation check is exact:

\[
\frac{11}{96}+2\left(-\frac7{96}\right)+2\left(\frac1{64}\right)=0.
\]

## Source target

The separated-spin identity for the physical source is $F(m,t)=2\Delta_mq_2(m,t)-1$ for $m\geq1$. Thus any proposed compact-contour source must reproduce

\[
2\Delta_m[t^4]q_2(m,t)
=
\begin{cases}
-7/96,&m=1,\\
1/64,&m=2,\\
0,&m\geq3,
\end{cases}
\tag{12}
\]

as well as the complete family of leading constraints (1). Equation (12) constrains spatial differences; it does not fix affine-in-$m$ source terms or a counting convention at $m=0$. Matching these targets is stronger than the single zero-separation quadratic-current check, but even matching every leading-distance coefficient would leave the other time jets and the large-time stationary profile unresolved.
