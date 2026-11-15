# Rational anchor history multiplicity

Date: 2026-11-15. Status: exact finite combinatorial reindexing, not independently reviewed. The general formula retains the grouped cutoff prescription. Its final refinement applies the separately supplied fixed-order absolute-integrability theorem to bare chamber leaves and their local residue images; it removes the row-cutoff average in that scope, while retaining the source-circle-rank average. No uniform-order estimate or canonical lower-order contour identification is asserted. No numerical calculation was used.

The deterministic first-stage recursion in [the vertical chamber](rational-vertical-chamber.md) has a precise history bijection. There is exactly one history for every partition of the original row labels into ordered trains, with one free or old-source-anchor tag on each train. Consequently, deleting a distinguished anchored top row has exactly $n$ row-label lifts. The source-sector identity contributes the other factor $n$ only after averaging the $r$ possible positions of the removed shifted-source circle. Together with [the local deletion law](rational-shifted-source-anchor.md), this gives $-1/2$ for a positive anchor-residue operation, or $+1/2$ after its chamber crossing sign, multiplying an explicitly induced-contour average. For bare chamber leaves and their local deletion images, fixed-order absolute integrability makes the $n$ row-label lifts equal: only the $r$ source-circle ranks and any context-selection weights remain. This still does not identify the result with a single canonical lower-order coefficient.

## History bijection

Fix the source labels and any total deterministic rule for selecting the next unprocessed train. A train is written from its top to its bottom as an ordered list of original row labels. A first-stage terminal datum is an unordered collection of such lists partitioning $[n]$, each tagged either free or anchored at one specified original source $q_j-1$. The source index is part of the tag, including when several trains use the same source index.

Every terminal datum has exactly one first-stage history. To reconstruct it, start from the singleton state and run the prescribed selection rule. Inductively, every current train is a consecutive interval of one target list. Let $T$ be the selected unprocessed block.

* If the top label of $T$ is the head of its target list, choose that list's specified terminal tag. Later blocks can still be appended below $T$.
* Otherwise, the immediate predecessor of the top label of $T$ belongs to a unique other current block $P$. Since the blocks are disjoint intervals, that predecessor is the bottom of $P$. Take the lower-attachment branch appending $T$ below $P$.

Both operations are allowed by the chamber rule, including when $P$ is already free or anchored. They preserve the interval invariant. In the second case, any different attachment would make a permanent incorrect adjacency. In the first case, an attachment would permanently remove the eventual head, while a wrong terminal tag can never be changed. Thus every step is forced and valid. Each step decreases the number of unprocessed roots by exactly one, so the reconstructed history has exactly $n$ steps and terminates at the specified datum.

This proves existence and uniqueness without imposing a special label order. It also shows that the sign of a first-stage datum is exactly $(-1)^o$, where $o$ is its number of old-anchor tags. Fusion introduces no extra multiplicity or sign.

For example, the two length-two ordered trains $(1,2)$ and $(2,1)$ are distinct terminal data, each with one history. There are not two histories for either datum. More generally, if all $n+1$ terminal tag choices are retained formally, the unsigned number of histories with $k$ trains is the unsigned Lah number

\[
\frac{n!}{k!}\binom{n-1}{k-1}(n+1)^k.
\tag{1}
\]

This is only a count of the actual recursion. It does not identify different improper contour integrals.

## Distinguished anchor and its lift

Take a first-stage datum and distinguish one of its free trains of length $s\geq3$, together with a shifted source $b_j$. The second-stage positive anchor operation is the loop around $v=b_j+1$. The same counting applies to $s=2$ whenever a specified boundary prescription includes that operation.

Delete the top row label of the distinguished train, delete $b_j$ from the source-column list, and order-preservingly relabel the remaining row labels by $[n-1]$ and the remaining shifted-source labels by $[r-1]$. Record the following reduced data:

* The ordered remaining trains, with the shortened distinguished train marked. Its length is $s-1$.
* Every other train's original tag. An old anchor referring to $b_j$ becomes a reference to a retained marker $b_*$, rather than disappearing. The same rule applies to another new-anchor tag referring to this source if a later second-stage context is present.
* The removed source circle as the contour of $b_*$. The shortened top is $b_*$, and $db_*/(2\pi i)$ is its differential. All surviving source radii and their relative nesting are retained.
* The actual induced cutoff word and finite grouping of the parent history, and any specified second-stage context.
* The insertion in the second kernel. For $s=2$ it is $G_{b_*+1}+\tfrac12G_{b_*}$ at the shortened top. For $s\geq3$, the rows at $b_*-1,b_*$ become $G_{b_*-1}+\tfrac12G_{b_*}$ and $G_{b_*+1}+\tfrac12G_{b_*}$, respectively.

Here $G_x=(g(x-q'_a))_a$ uses the surviving source columns. The physical row positions, first determinant, row phases, and scalar row dressing remain those of the shortened train. The local insertion must be propagated through any subsequent anchor operation.

First omit the actual cutoff word and the removed source's radial rank from the reduced datum, retaining them as possible lift decorations. For each

\[
h\in\{1,\ldots,n\},\qquad j\in\{1,\ldots,r\},
\tag{2}
\]

there is exactly one labelled parent datum: insert row label $h$ at the top of the marked train, increase the other row labels in the order-preserving way, insert the removed shifted-source label at position $j$, and replace every marker reference by that label. The history bijection supplies exactly one parent history. Conversely, deletion recovers the reduced datum and $(h,j)$. Thus the unrestricted distinguished-anchor sum has exactly $nr$ lifts of each such reduced core. There is no additional train-length factor, interleaving factor, or history factor.

The terminal trains form an unordered collection throughout. Selecting the distinguished train makes its identity part of the datum; no extra factorial for reordering trains is introduced. If the later context imposes a condition, such as “this is the first new anchor in the prescribed second-stage order,” only the compatible lifts are retained. This restriction is represented below by an indicator rather than absorbed into a universal scalar multiplicity.

## Normalized pushforward

Write $r'=r-1$, $\ell=n-r$, and let $\mathcal J_{n-1,D}$ be the normalized reduced density, including $1/[2^{n-1}((n-1)!)^2]$ but not the source-sector binomial coefficient. The local positive residue is

\[
\operatorname{Res}_{v=b_j+1}\mathcal J_{n}
=-\frac{1}{2n^2}\,\mathfrak A_{b_*}\mathcal J_{n-1,D}.
\tag{3}
\]

For a reduced core $D$, denote the complete induced contour and finite grouped-cutoff functional of lift $(h,j)$ by $\mathcal I_{h,j;D}$. It includes all retained source-circle ranks and marker references. Let $\chi_{h,j;D}$ be one for an admitted lift and zero otherwise. In the unrestricted distinguished-anchor sum it is identically one. Define the induced average, at the level of the original finite grouped expression, by

\[
\overline{\mathcal I}_{n,r;D}[F]
:=\frac1{nr}\sum_{h=1}^n\sum_{j=1}^r
\chi_{h,j;D}\,\mathcal I_{h,j;D}[F].
\tag{4}
\]

Using the exact identity

\[
\binom nr=\frac nr\binom{n-1}{r-1},
\tag{5}
\]

the contribution associated with this reduced core is

\[
\boxed{
\binom nr\sum_{h,j}\chi_{h,j;D}
\mathcal I_{h,j;D}
\left[-\frac1{2n^2}\mathfrak A_{b_*}\mathcal J_{n-1,D}\right]
=-\frac12\binom{n-1}{r-1}
\overline{\mathcal I}_{n,r;D}
\left[\mathfrak A_{b_*}\mathcal J_{n-1,D}\right].
}
\tag{6}
\]

Signs from other old or new anchors are retained inside the context, or equivalently multiplied on both sides. The distinguished second-stage crossing itself has sign minus. Including it changes the displayed prefactor from $-1/2$ to $+1/2$.

Before averaging, one specific $(h,j)$ lift has coefficient

\[
-\frac1{2nr}\binom{n-1}{r-1}
\tag{7}
\]

for the positive residue. Thus a fully decorated lift does not separately have coefficient $-1/2$. That number belongs to the induced average. If exactly $M$ of the $nr$ lifts satisfy a context restriction and their functionals happened to agree, the coefficient of that common functional would be $-M/(2nr)$ times the reduced-sector binomial. Equation (6) remains valid without either assumption.

Summing $r=1,\ldots,n$ becomes the full lower-sector sum $r'=0,\ldots,n-1$. The binomial factors then have precisely the lower-order form, but the averaged contour functionals and insertions still carry their parent-order data. No term in this derivation replaces them by the original compact lower-order coefficient.

## Counting a full anchor family once

An unrestricted sum with one distinguished new-anchor occurrence counts a chamber leaf with $a\geq1$ new anchors exactly $a$ times. It must not be mistaken for the complete nonempty-anchor family counted once.

There are two exact ways to avoid this overcounting. One may select the first new anchor in the deterministic second-stage order and keep its compatibility indicator in (4). Alternatively, mark every new anchor and attach weight $1/a$ to each marked occurrence. The latter weight can be included inside $\mathcal I_{h,j;D}$, while all other anchor loops act on the modified kernel after (3). Both prescriptions retain the finite chamber grouping. Neither yields a power of the bare one-anchor insertion by dropping the other contexts.

In particular, repeated new anchors at the same original source are retained as actual contour operations. Removing that source column once does not license another application of the unmodified local rule. Possible zeros or additional cancellations are questions about the propagated inserted kernel, not missing combinatorial factors.

## Source-cycle distinction

The history bijection assigns a cutoff chronology to each labelled terminal datum. Different row labellings of one unlabelled length profile can have different chronologies. For the least-unprocessed-head-label rule, the datum with free trains $(1,2)$ and $(3)$ introduces the length-two free root before the singleton, whereas $(2,3)$ and $(1)$ introduces the singleton first. The original chamber theorem alone defines grouped ordered limits and does not identify arbitrary reordered individual improper integrals. The absolute-integrability refinement below removes this distinction for bare leaves and the specified local deletion images.

There is a separate source issue. The distinct source radii are held fixed until the complete deformation family is recombined. Removing $b_j$ makes its particular circle the shortened top contour. Its position relative to every surviving shifted-source circle, and the fact that it lies inside every unshifted-source circle, survive deletion. The different values of $j$ cannot be replaced by a single convenient contour using permutation symmetry of the rational density alone. Such a replacement would require a contour identity retaining its crossing terms.

Therefore the multiplicity problem has no hidden factorial obstruction: the row histories are exactly classified, and the normalization cancellation in (6) is exact. The source-cycle operation, its context, and the propagated kernel insertion remain present even after every row label and every source sector has been summed.

## Fixed-order absolute-contour refinement

Apply the [fixed-order absolute-integrability theorem](rational-chamber-absolute-integrability.md) in its stated scope: bare chamber leaves, uniformly on their prescribed compact distinct-source and anchor cycles, and local source-residue images obtained using uniform compact Cauchy loops. Centered free trains and the prescribed length-two contour detours are included when supplied by that theorem. This is a statement at a fixed integration order; its constants are not required to be uniform in $n$.

Fix a reduced core $D$ and a removed shifted-source rank $j$. Its $n$ row-label lifts can be written explicitly by mapping every surviving label $k$ to

\[
\iota_h(k)=k+\mathbf 1_{\{k\geq h\}},
\qquad h=1,\ldots,n,
\tag{8}
\]

and prepending $h$ to the distinguished train. All physical row positions, source-circle ranks, spectator contour shapes, marker references, and local kernel insertions are the same after this relabelling. The product of the two determinants is invariant under consistent row relabelling. The history bijection may change the cutoff word, but absolute Fubini identifies these ordered limits. Uniformity on the compact residue loops gives the same conclusion after the local anchor deletion. Therefore, for these images,

\[
\boxed{
\mathcal I_{h,j;D}[\mathfrak A_{b_*}\mathcal J_{n-1,D}]
=\mathcal I_{j;D}[\mathfrak A_{b_*}\mathcal J_{n-1,D}]
\quad\text{for every }h.
}
\tag{9}
\]

This equality keeps the complete spectator contour and source-reference decoration fixed. It does not move any compact source or anchor contour.

For an admitted-context indicator, set

\[
m_{j,D}=\sum_{h=1}^{n}\chi_{h,j;D}.
\]

Equation (6) now becomes the more precise positive-residue identity

\[
\boxed{
-\frac12\binom{n-1}{r-1}\frac1r
\sum_{j=1}^{r}\frac{m_{j,D}}n
\mathcal I_{j;D}
\left[\mathfrak A_{b_*}\mathcal J_{n-1,D}\right].
}
\tag{10}
\]

In the unrestricted distinguished-anchor family, $m_{j,D}=n$ for every $j$, and (10) is exactly $-1/2$ times the reduced-sector binomial and the $r$-term source-rank average. Including the distinguished chamber crossing changes $-1/2$ to $+1/2$. For a fixed admitted source rank $j$, summing all $n$ row-label lifts gives coefficient $-\binom{n-1}{r-1}/(2r)$ before that crossing sign.

There is a concrete selector example. Suppose the second-stage rule processes eligible trains by increasing original head label, and use the first-new-anchor convention. Let $t_1,\ldots,t_k$ be the reduced head labels of the other trains that carry new-anchor tags in this leaf. In lift $h$, the distinguished train is first exactly when $h<\iota_h(t_i)$ for all $i$, equivalently $h\leq t_i$ for all $i$. Hence

\[
\boxed{
m_{j,D}=\begin{cases}
\min_i t_i,&k\geq1,\\
n,&k=0.
\end{cases}
}
\tag{11}
\]

This count is independent of $j$ for this label-based selector. Nonanchored trains processed earlier do not affect the test. Thus the first-anchor convention may leave a nontrivial scalar fraction $\min_i t_i/n$ even after all cutoff orders have become equivalent. The alternative marking weight $1/a$ described above retains its own explicit factor instead.

The scope of (9) matters. It applies to an inserted density when that density is the actual local residue image of a bare chamber leaf on the prescribed compact loops. It does not automatically apply to a general decorated-kernel re-expansion, arbitrary later train joins, or a consecutive anchor chain whose inherited source contours have first been transported without a proved identity. The [consecutive anchor-chain theorem](rational-anchor-chain.md) supplies a local meromorphic recurrence; applying (9) to any further contour realization of that recurrence requires the same bare-leaf-image or independently proved absolute-integrability premise.

The fixed-order improvement therefore resolves the row-cutoff part of the multiplicity problem. The remaining average in (10) is over actual source-circle ranks, with context weights and the kernel insertion retained. It is not an average over row histories, and it supplies no permission to replace the shortened top's inherited source circle by the ordinary compact row circle.
