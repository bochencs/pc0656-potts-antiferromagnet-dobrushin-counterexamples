# Failure of universal convergence for mixed boundaries in the three-state Potts antiferromagnet

## Statement

Use the nearest-neighbor graph of \(\mathbb Z^d\). Write \(x\) as even or odd according to \(\sum_i x_i\bmod 2\). A domain is a nonempty finite connected vertex set with connected complement. Its external boundary consists of the vertices outside it adjacent to it. Call a domain admissible if every external boundary vertex in \(x_1\ge0\) is even and every other external boundary vertex is odd. Pin the former to 0 and the latter to 1. With \(t=e^{-\beta}\) the probability of a coloring by \(\{0,1,2\}\) is proportional to the product of
\[
 K(a,b)=t^{[a=b]}
\]
over the edges having at least one endpoint in the domain, with \(a,b\) the endpoint colors. Here brackets denote indicators. A sequence is admissible if each domain is admissible and its \(n\)-th member contains \([-n,n]^d\). Convergence means convergence on every finite set.

**Theorem.** There is an absolute constant \(C\) such that, for
\[
 d\ge \max\{4,C\,3^{12}(\log 3)^6\},\qquad
 \beta\ge 9C(\log d)^{3/2}d^{-1/4},\qquad
 0<t<1\ \text{transcendental},
\]
the following statements hold.

1. There is an admissible sequence along which the laws do not converge.
2. There is an admissible sequence along which the laws converge to a Gibbs state invariant under every parity-preserving translation.

All subsequential limits of admissible sequences are Gibbs states. Thus the Gibbs assertion conditional on convergence holds. Both universal convergence and the proposed universal breaking of translation symmetry fail. Indeed the algebraic numbers are countable, so for every sufficiently large fixed \(d\) the counterexamples occur at arbitrarily large finite \(\beta\), even outside a countable exceptional set above the displayed threshold. The temperature is held fixed along each sequence. No assertion about interface localization in boxes of bounded aspect ratio is needed or implied.

This answers the question with the domain quantifier of [Feldheim and Spinka, *Long-range order in the 3-state antiferromagnetic Potts model in high dimensions*, p. 6](https://arxiv.org/pdf/1511.07877v3#page=6). The proof uses the ordered-phase estimates in [Peled and Spinka, *Long-range order in discrete spin systems*, version 3](https://arxiv.org/pdf/2010.03177v3), denoted PS. The displayed bounds are their (7) at \(q=3\), with the absolute constant enlarged if necessary. In this model the maximal-weight color pairs are precisely the unequal pairs. The maximal-product compatible nonempty color classes are the six ordered partitions into a singleton and a doubleton. All are equivalent by color permutation and sublattice exchange. PS §3.5.1 verifies their condition (18) in this regime. We state the specific estimates as they are used below.

A Gibbs state here means a law with the specified finite-volume conditional distributions given the exterior, often called the DLR equations. For any fixed finite set, once it and its neighbors lie in the domain, resampling it according to the specification preserves the finite-volume measure. Testing against cylinder functions and passing to a local limit proves the same identities there, since the resampling kernel uses just finitely many sites. Testing also against arbitrary exterior cylinder indicators gives the conditional laws by a monotone class argument. This proves the assertion about subsequential limits. We use compactness of the spin product and of probability measures on compact metric spaces throughout.

## Proof strategy

Consider a slab of fixed thickness and very large transverse width. Moving the dividing height of the side boundary changes its log partition function by at most a constant times the perimeter of its transverse section. To translate this fact into comparisons of local probabilities, we construct finite additions to its upper face, called caps. Their weights span all local functions invariant under swapping colors 1 and 2. This finite-dimensional assertion is proved first. It uses the freedom to choose the shape of the domain while keeping every prescribed pin unchanged.

Averaging cap activities over small positive intervals gives one slab law that can be obtained at any of the dividing heights by positive mixtures of admissible domains. A bottom pin recovers the observable information lost under the color swap. Taking a half-space limit, universal convergence would make observations deep below the top asymptotically independent of any fixed swap-invariant observation. The ordered-phase estimates instead give a common choice of the ordered sublattice at two large depths with high probability. Reflection turns this into a contradiction. Finally the slab construction alone yields a periodic limit along an individual admissible sequence.

## The cap spanning lemma

Write \(J=(12)\) for simultaneous exchange of colors 1 and 2. On the upper side all exterior pins have color 0. A section of a straight shaft is a finite transverse rectangle of free spins, with an identical section on the next layer. The fringe consists of the compulsory odd sites adjacent to the rectangular solid. A continuation weight is the function of the section spins obtained by summing the Boltzmann factors for everything beyond this section, with no double counting at the cut.

**Lemma.** Let \(d\ge4\) and let \(t\in(0,1)\) be transcendental. For every finite rectangular section, a finite family of continuations gives weights spanning the space of all \(J\)-invariant real functions of the section spins. Each continuation, with the attachment described in the slab comparison, respects the prescribed exterior parity and connectedness of the complement. There is no bound on the size of the required finite additions. They can be used independently at sufficiently separated positions.

### Geometric construction of the cap

For this construction assume \(d\ge4\). Write the rectangular section of the first shaft as \(D=I_2\times\cdots\times I_d\), with finite nonempty integer intervals. We describe the sites included before the parity correction as the **solid**. In the upper part of the construction include also every odd neighbor of this solid. An odd neighbor already in the solid is counted only once. Every exposed neighbor of the resulting set is even. The modification at the base of the first shaft is as in the attachment argument.

#### One split and its separating sections

Use coordinates \((z,x)\) in the plane of the split, translating the height of the split to zero. In the other coordinates take the product with a fixed rectangle \(R'\), possibly with singleton sides. Near the split use the planar solid
\[
 \{z\le0,\ a\le x\le b\}
 \ \cup\ \{z\ge1,\ a\le x\le b-1\}
 \ \cup\ \{z=0,\ x\ge b+1\}
 \ \cup\ \{(-1,b+1)\},
\]
and add \((1,b)\) if \(a<b\). Thus the last slice departs along the positive \(x\)-axis, while the other slices continue along the positive \(z\)-axis. If \(a=b\), this is a right-angle turn without an upward continuation. The three sections, omitting the empty one, are
\[
 \{-2\}\times[a,b],\qquad
 \{2\}\times[a,b-1],\qquad
 \{0\}\times\{b+2\},
\]
each times \(R'\). Sections on the incident straight shafts can be placed farther out.

The odd sites added outside the solid have no edges between them. Summing one out gives a factor on its solid neighbors, with the remaining neighboring spins fixed to 0. A site outside \(R'\) that touches the solid has only one such neighbor, by rectangularity. In the plane the only exterior positions with two or more solid neighbors are
\[
 (-2,b+1),\quad (-1,b+2),\quad
 (2,b),\quad (1,b+1),
\]
where the last two are omitted for a turn. Indeed below the split the right edge of the rectangular column steps from \(b\) to \(b+1\) at \(z=-1\), and above it the right edge steps from \(b\) at \(z=1\) to \(b-1\) at \(z=2\) when there is a continuation. At \(z=0\) the row extends to the right. Checking the sites just outside these rows gives the list. Only positions of odd lattice parity on this list contribute summed spins. Each couples two sites within the piece including its sections. In particular none bypasses any of the sections. On straight rectangular portions all additional odd sites meet just one solid vertex. Thus after summation the indicated sections separate the incident shafts from the interior. Single-site factors and edges wholly within a section may be assigned to either adjoining piece, exactly once.

#### Passing from a rectangular section to widely separated points

Use a spacing \(G=400\) and a mesh \(h=G/4\), with both symbols local to this construction. Start with the shaft in direction \(e_1\). At stage \(j=1,\ldots,d-1\), turn the incoming shafts from direction \(e_j\) to direction \(e_{j+1}\) using the preceding splits with \(z\) along \(e_j\) and \(x\) along \(e_{j+1}\). All earlier coordinates \(1,\ldots,j-1\) of each shaft are fixed, and the as yet unused section is \(I_{j+1}\times\cdots\times I_d\). Split off the largest remaining value of \(x\), then the next largest, and so on, ending with the turn of the last slice. Assign the successive split heights to consecutive elements of a set \(S_j\) of \(|I_{j+1}|\) consecutive multiples of \(G\). Use the same heights on all incoming shafts at this stage. Choose \(\min S_1\ge 3G\), with the first split arbitrarily far above the attachment, and
\[
 \min S_j\ge 3G+\max(0,\max I_j)\qquad (2\le j<d).
\]
Use the solid between successive splits as a straight shaft of the remaining width. Each newly turned shaft is continued straight to the first split of the next stage or to the final section. These prescriptions agree on common straight portions. One can cut between stages at the coordinate \(x_j=\max(0,\max I_j)+G\) for \(2\le j<d\).

At each stage the incoming shafts differ in some fixed earlier coordinate by at least \(G\). Departing shafts of one incoming shaft are separated by \(G\) in the current height coordinate. In the distance-ten neighborhood of a split the only pieces are its own incoming, continuing and departing shafts, with their specified corner cells. Indeed the next stage begins beyond every \(I_{j+1}\) with a margin of at least \(3G\), and all earlier stages before the incoming straight portions have \(x_j\) in or immediately next to \(I_j\). Different stages separated by at least one intervening stage are separated in the corresponding already fixed coordinate. Consequently the local separating-section check applies throughout, including the straight portions between stages.

Choose \(T\) a multiple of \(G\) greater than \(\max(0,\max I_d)+3G\). The final solid has one single-site shaft in direction \(e_d\) at each position in \(S_1\times\cdots\times S_{d-1}\), continued to \(x_d=T\). These terminals are all even. Each original section site has one terminal since the successive splits replace each coordinate by its assigned split height. In particular the number of section spins is conserved. All choices described so far are fixed independently of the continuation past the terminals.

#### Connecting a subset of even cardinality

An unused terminal may be stopped there or extended by two straight sites. In either case include the compulsory odd neighbors. Pair the selected terminals arbitrarily. Assign each pair a separate height \(T+\ell G\) with distinct positive integers \(\ell\). Extend both its shafts to this height and join their endpoints by a path in the horizontal plane there. The following rule prevents contact with any other vertical shaft.

Write the two transverse labels as \(s,t'\in G\mathbb Z^{d-1}\). Choose a coordinate \(i\) in which they differ, a different coordinate \(j\), and \(\tau=\operatorname{sign}(t'_i-s_i)\). Starting at \(s\), perform the following successive changes, each by a straight segment.

1. Increase coordinate \(j\) by \(h\), then change coordinate \(i\) to \(s_i+\tau h\).
2. Change each coordinate other than \(i,j\) to its target value in any fixed order.
3. Change coordinate \(j\) to \(t'_j+h\), then coordinate \(i\) to \(t'_i\), then coordinate \(j\) to \(t'_j\).

Discard zero moves and coalesce consecutive moves in the same direction. Apart from the first and last short segments, at least one of \(i,j\) stays off the \(G\)-grid by at least \(h\). The end segments lie within \(h\) of their own terminal labels. Every other vertical shaft is therefore at distance at least \(h\). The path is simple. Coordinate \(i\) moves monotonically, its intermediate level being distinct from both endpoint levels. At this intermediate level each remaining coordinate moves at most once. Hence the first and last \(j\)-segments cannot intersect any nonincident segment, and there is no return along the intermediate part. All vertices of turns lie on the grid \(h\mathbb Z^d\), so disjoint nonincident segments have lattice distance at least \(h\). Different pairs use different heights and avoid each other's vertical shafts. At each right-angle turn use a rotated or reflected copy of the one-slice turn above. In particular include the cell obtained from the turning point by stepping once backwards along the incoming direction and once forwards along the outgoing direction. These changes and the mandatory odd neighbors cannot connect separate paths. The connections remain high above the slab, since the first coordinate never goes below the least first-coordinate label.

#### Escape from the complement

We give the escape check since an odd-neighbor enlargement of an arbitrary connected set can enclose isolated even holes. In this upper region the only sites added to the solid are odd sites at distance one. Thus distance at least two from the solid suffices for an exterior path. A surviving point at distance one is even and needs a first step to distance at least two.

First consider \(x_1\ge3,\ x_d\le T,\ x_2\le X\), where \(X=\max(0,\max I_2)+G\). In this range and for several steps past \(X\), the solid of the first stage is a planar set in \((x_1,x_2)\) times \(I_3\times\cdots\times I_d\). The lower end is the original straight shaft. If a coordinate from 3 through \(d\) is outside its interval, move it farther out to distance at least two. If the planar projection is at distance at least two from its planar solid, move coordinate 3 outwards until beyond its interval by at least two. In either case one can then escape with that coordinate outside the interval, for instance by increasing \(x_1\) indefinitely. If moving \(x_d\) outwards crosses the terminal plane, recall that all terminal connections have \(x_2\ge\min S_2>X+10\). No other shafts enter this escape region.

It remains in this first range to check a point with the other coordinates in their intervals whose planar projection is at distance one. Along a straight side it has an outward step to planar distance two. For a split use the local coordinates above. On the left, move towards decreasing \(x\). At \(x=b+1,\ z\le-2\), move right. At \(x=b,\ z\ge2\) on a continuing shaft, move right. At \((1,b+1)\) move up. For \(x\ge b+2,\ z=\pm1\) move away from the row \(z=0\). For a turn the remaining case \((1,b)\) moves up. These cover the adjacent exterior positions and each stated step ends at distance at least two. The split levels are too far apart for another split to interfere. Near \(x_1=3\) the only needed planar move is laterally outward from the original straight rectangle, which also avoids the base. After this step coordinate 3 gives the escape as above.

Next let \(x_1\ge3,\ x_d\le T,\ x_2>X\). Near and throughout this range the solid has first coordinate in \(S_1\). If necessary move in the first coordinate away from its nearest such level until their distance is at least two, using the positive direction at a tie. Starting on a level but outside the solid, the first step away increases the distance from all solid points on that level from at least one to at least two. The separation of levels prevents any conflict. This move is needed only near levels well above the base. Now increase \(x_2\) indefinitely, remaining clear of the solid. The horizontal bridges above \(T\) are too far away to affect this path.

Finally suppose \(x_1\ge3,\ x_d>T\). In this region the solid follows edges of the grid \(h\mathbb Z^d\), apart from the single inward corner cells and possible stopped straight segments, with only the vertical lines present close to \(T\). A point whose coordinates include two at distance at least four from \(h\mathbb Z\) can escape by increasing a third coordinate other than \(x_1\) if desired. The two distances stay fixed. At least one of the two coordinates is transverse to any grid edge, even after a one-step displacement of a corner cell. Thus the path remains at distance at least two from the solid.

To reach this situation locally, suppose at most one coordinate is that far from the grid. If one coordinate has distance greater than 20, within lattice distance ten only a straight segment parallel to this coordinate can occur, since all other grid edges fix it at a multiple of \(h\). Otherwise the point is within 20 in each coordinate of a unique grid vertex. Within lattice distance ten, every possible edge is incident to that vertex, since \(h=100\). The disjoint simple paths have degree at most two there. Consequently in either case all local solid points, including a possible filled corner, lie in a coordinate plane through grid levels, with all but two coordinates fixed. A stopped segment is a subset of the same grid edge. If no local solid point occurs, the following moves are unrestricted. Otherwise choose two of the fixed coordinates, possible since \(d\ge4\), and increase their distances from the fixed grid levels to at least four by moving away one unit at a time. This takes at most eight steps. Each step strictly increases the distance to the local solid and more distant solid points cannot be reached. At a grid level use the positive direction. Near \(x_d=T\) only vertical shafts occur, so choose both coordinates transverse to them. Near \(x_1=3\) no terminal construction is close, and the moves can be taken without decreasing \(x_1\) below 3. This gives the claimed escape in all cases.

All pieces are finite and connected to the incoming shaft. The checks above leave no bounded exterior component in the cap. They apply with the base escape check in the attachment argument. In a construction with several copies one takes disjoint transverse rectangles containing their entire projections, with a margin greater than ten. An escape path need only be followed until it leaves its own transverse rectangle or goes above all caps. At the clear transverse boundary it can proceed vertically to infinity. Since the exterior of a large finite box in dimension at least two is connected, these escapes prove connectedness of the complement.

#### Composition

Cut the fixed network across straight sections between consecutive operations. After summing out odd neighbors as above, the only common variables of successive pieces are the section spins, with every local factor counted once. A straight step acts by a tensor product of \(K\)'s and positive diagonal factors. At a split one uses the transfer from the input section to the **joint** pair of output sections, tensored with the identity on all other current sections. No independence of the values assigned to different output sections is needed. Thus when the local split and turn matrices are invertible, composing these maps sends the space of all weights on the final terminals bijectively to the space of all weights on the incoming rectangular section. Every map commutes with simultaneous interchange of 1 and 2, as all upper pins are 0. Invertibility then gives a bijection also on the invariant subspaces. Beyond the terminal sections the stopped or extended single shafts and the selected pair connections have disjoint interiors and no shared fringe factors. Their contributions there multiply.

### Transfer through a split

We prove the following local statement, including the case of a turn. If the input section has \(N\) sites, the transfer to the joint output section is square of size \(3^N\) and
\[
             \operatorname{ord}_{t=1}\det M_{\rm raw}(t)=8N3^{N-1}.
\]
Here \(M_{\rm raw}\) sums the internal spins with the original edge weights. Multiplying by section factors that are diagonal and nonzero at 1 leaves this order unchanged. The proof first classifies the terms of least possible degree in each Fourier coefficient. It then uses their weights to prove nonsingularity. In particular, counting shortest paths alone would not rule out cancellations.

#### The finite graph and its terminals

Translate the splitting coordinate to \(y=x-b\), put \(\ell=a-b\le0\), and use coordinates \((z,y,w)\). The set of \(w\)'s is the entire finite integer rectangle \(R'\). Singleton intervals are allowed, and an empty product has one element. Set
\[
 I=[\ell,0]\cap\mathbb Z,\qquad
 V=(I\setminus\{0\})\times R',\qquad T=\{0\}\times R',\qquad
 \Omega=V\sqcup T,\qquad N=|\Omega|.
\]
Here \(T\) denotes turning labels locally. For \(j=(i,w)\in\Omega\) the **terminals** are the fixed spins at the two cuts
\[
 A_j^-=(-2,i,w),\qquad
 A_j^+=
 \begin{cases}
 (2,i,w)&j\in V,\\
 (0,2,w)&j\in T .
 \end{cases}
\]
In particular \(A_j^-\) and \(A_j^+\) are distinct terminals even for the same label. These cuts are local to the split, separate from the isolated even sites at the end of the whole construction.

The internal solid \(U_0\) is the product with \(R'\) of the following planar set
\[
  (\{-1,0\}\times I)\ \cup\ \{(-1,1),(0,1)\}
  \ \cup\
  \begin{cases}
  \{1\}\times I & \ell<0,\\
  \varnothing & \ell=0 .
  \end{cases}
\]
The last row includes the filled cell \((1,0)\) when the upward shaft exists. Take as internal vertices \(U\) the set \(U_0\) together with every odd neighbor of \(U_0\) outside the solid, excluding the terminals. Parity is inherited from the original lattice. Thus for a fixed offset \(\delta\in\{0,1\}\) a vertex is odd when \(z+y+\sum_k w_k+\delta\) is odd. Keep every nearest-neighbor edge on \(U\) and the terminals having at least one endpoint in \(U\). Complete each missing neighbor of a vertex of \(U\) by a fixed color-0 pin, counting one edge per incidence. Denote this edge set by \(\mathcal E\). With the two terminal strings fixed to \(x^-,x^+\) and the pins fixed to 0, the entry is
\[
 M_{\rm raw}(x^-,x^+)
    =\sum_{\eta\in\{0,1,2\}^{U}}
        \prod_{\{v,v'\}\in\mathcal E} K(c_v,c_{v'}),
 \qquad c|_U=\eta,\qquad c_{A_j^\pm}=x^\pm_j .
\]

Indeed, the straight solids beyond the cuts start at \(z=-3\), \(z=3\) or \(y=3\) in the corresponding rectangles. The extreme coordinates of \(U_0\) in those directions are \(-1,1,1\) respectively (the upper shaft is omitted for a turn). Thus a path of length at most two from \(U_0\) to such a solid must take two axial steps, with all transverse coordinates fixed at those of the destination. It passes through the corresponding terminal. Thus no internal fringe spin meets a solid beyond a cut. Added fringe spins are pairwise nonadjacent. Every free neighbor of an internal vertex is therefore included above. A fringe spin meeting a terminal but no internal site contributes a section factor if all its solid neighbors are terminals. If it also meets the adjoining piece, assign it to that piece. Edges within a section and all its single-site factors are accounted for once in composition. Factors confined to the fixed spins on one side give diagonal multipliers, positive at \(t=1\) and at all \(t>0\).

#### Ports and midpoints

For sign \(\sigma\in\{-,+\}\) let \(\mathcal P_j^\sigma\) be the neighbors of \(A_j^\sigma\) in \(U\). The **port graph** on that side is the nearest-neighbor graph induced by \(\bigcup_j \mathcal P_j^\sigma\), with each vertex marked by its terminal label. In the following lists suppress the common \(w\) and write \(e(w)=\delta+\sum_k w_k\pmod 2\). The complete lists are
\[
\begin{array}{c|c|c}
 &\text{always present}&\text{additional port and condition}\\ \hline
 \mathcal P^-_{(i,w)} &(-1,i)&(-2,1)\quad i=0,\ e(w)=0\\
 \mathcal P^+_{(i,w)},\ i<0 &(1,i)&(2,0)\quad i=-1,\ e(w)=1\\
 \mathcal P^+_{(0,w)} &(0,1)&(-1,2)\quad e(w)=0 .
\end{array}
\]
To verify completeness, a step from a terminal in a \(w\)-direction stays in its section or leaves \(R'\), in which case the new site cannot touch \(U_0\). In the plane an axial step inward gives the always present port, and the outward step leaves the piece. Of the remaining steps, the only ones leaving a section and reaching a neighbor of \(U_0\) are the step right from \((-2,0)\) to \((-2,1)\), right from \((2,-1)\) to \((2,0)\), and down from \((0,2)\) to \((-1,2)\). They touch \((-1,1),(1,0),(-1,1)\), respectively. The oddness test gives the last column. The possible shared fringe site \((1,1)\) touches no terminal.

The lists show that each port belongs to just one terminal. The always present input ports have exactly the rectangular adjacencies of \(\Omega\). On output the always present ports have the rectangular adjacencies of \(V\) and of \(T\) separately. Each additional port is isolated in its own port graph. Its planar distance to every always present port on that side is at least two, and two copies of an additional port at neighboring \(w\)'s cannot both be odd. The two output groups have no port edge between them, since their terminals have lattice distance at least \(2+3=5\).

For an input label \((i,w)\) and output label \((i',w')\), the lattice distance between terminals is
\[
 \begin{cases}
 4+|i-i'|+\sum_k|w_k-w'_k| & i'<0,\\
 4-i+\sum_k|w_k-w'_k| & i'=0 .
 \end{cases}
\]
It is at least four, with equality exactly for matching labels. In particular the opposite port sets are disjoint and have no edge between them. Define \(H_j\) to be the possible middle vertices of four-edge paths between matching terminals with all three intermediate vertices internal. Directly,
\[
 H_{(i,w)}=
 \begin{cases}
 \{(0,i,w)\}&i<0,\\
 \{(0,0,w),(-1,1,w)\}&i=0 .
 \end{cases}
\]
Indeed the straight path has only axial steps. A turning path has two positive steps in each planar coordinate and no change in \(w\). Its third possible midpoint \((-2,2,w)\) is outside the solid and has no solid neighbor. Both displayed turning midpoints are reached via \((-1,0,w)\) and lead to \((0,1,w)\). More precisely, the port incidences of a midpoint are
\[
\begin{array}{c|c|c}
 \text{midpoint}&\text{input neighbors among ports}&\text{output neighbors among ports}\\ \hline
 (0,i),\ i<0 & (-1,i)&(1,i)\\
 (0,0)&(-1,0)&(0,1)\\
 (-1,1)&(-1,0),\ (-2,1)\text{ if present}
 &(0,1),\ (-1,2)\text{ if present}.
\end{array}
\]
This follows by intersecting the unit neighborhoods with the port lists. In particular the lists \(H_j\) are pairwise disjoint and contain no port. After removing all ports marked by \(V\), the reflection
\[
                    (z,y,w)\longmapsto(-y,-z,w)
\]
maps the input turning terminals and ports to their output counterparts, fixes each turning midpoint and preserves its incidences. It preserves parity because \(-y-z\equiv z+y\pmod 2\). Only this restricted symmetry will be used.

#### Removing one-sided factors

View colors as \(\mathbb Z/3\mathbb Z\) and put \(\chi(c)=\exp(2\pi\mathrm i c/3)\). Since \(1+\chi(1)+\chi(2)=0\), the sum of \(\chi(qc)\) over the three colors is zero for \(q=\pm1\) and three for \(q=0\). Hence
\[
 K(c,c')=\frac{t+2}{3}
 \left(1+u\sum_{q=\pm1}\chi(qc)\chi(-qc')\right),
 \qquad u=\frac{t-1}{t+2}.
\]
The change of variable preserves order at \(t=1\). Drop the scalar per edge, replace each internal sum by a uniform average and give the factor of each edge \(e\) its own variable \(u_e\) in place of \(u\). The resulting kernel \(M\) has constant term 1 at every pair of terminal configurations, now denoted by \((x,y)=(x^-,x^+)\). The discarded scalar factors are units, meaning series with nonzero constant term.

Write \(\mathcal S_W=\{0,1,-1\}^W\), \(S(\alpha)=\{j:\alpha_j\ne0\}\), \(s(\alpha)=|S(\alpha)|\), and \(\chi_\alpha(x)=\prod_j\chi(\alpha_j x_j)\). Work with series entry by entry. In \(\log M\) retain only the coefficients of \(\chi_\alpha(x)\overline{\chi_\gamma(y)}\) with both strings nonzero. Call this mixed part \(F\) and put \(M_*=\exp F\). Indeed \(\log M-F=f(x)+g(y)\), assigning the constant character to just one summand. Both series have zero constant term in the edge variables. Exponentiating multiplies \(M\) by row and column units \(\exp(-f),\exp(-g)\). The logarithm and exponential here are scalar formal operations, so every fixed positive degree uses only finitely many terms.

After setting all \(u_e=u\), write
\[
 M_*(x,y)=\sum_{\alpha,\gamma\in\mathcal S_\Omega}
       D_{\alpha\gamma}(u)\,\chi_\alpha(x)\overline{\chi_\gamma(y)} .
\]
The character matrix has orthogonal columns of squared norm \(3^N\) by the one-spin sum above. This basis change on both sides alters the determinant by a nonzero constant.

#### The order bound and every equality case

First consider one monomial of \(F\), before identifying the edge variables. Use the **support** of the monomial to mean the set of distinct edges occurring, and its degree \(k\) to count them with multiplicity.

1. **Connectivity through internal spins.** Set variables outside the support to zero. If the edges split into two nonempty sets with disjoint internal endpoint sets, their averages factor for every fixed terminal coloring, by independence. This holds even if the sets meet at a terminal or pin. The logarithm is then a sum and has zero coefficient for the monomial involving both sets. Fourier projection cannot change this zero. Thus for a nonzero coefficient the internal vertices touched by the edges are connected by supported internal-to-internal edges. In particular the contacts at fixed spins cannot be used to connect components.

2. **Counting.** Let \(n_-,n_+\) count distinct touched terminals on each side, \(n=n_-+n_+\), and \(h\) count distinct touched internal vertices. Both sides are touched since the Fourier term is mixed and a coefficient depends only on touched terminals. At least \(n\) terminal edges are required. Select one at each terminal. Their \(n\) ports are distinct. A connected graph containing these ports must have at least one more vertex, since no input port is adjacent to an output port. Hence \(h\ge n+1\). A connected graph on \(h\) vertices requires at least \(h-1\) distinct internal edges, as each edge can reduce the number of components by at most one. If \(p\) distinct pin edges occur, then
   \[
                       k\ge n+(h-1)+p\ge 2n+p .
   \]

3. **Shape at equality.** If \(k=2n\), all inequalities are equalities. There are no pin edges, no repeated powers, just one edge at each terminal, and a connected graph with \(n+1\) internal vertices and \(n\) internal edges. This graph is a tree, since deleting an edge of a cycle would contradict the edge bound. Call the unique vertex other than the selected ports its **center** \(m\). A path from one side to the other has to use \(m\), so it has port neighbors on both sides. It cannot itself be any terminal's port, even an unselected one, since then the opposite neighbor would give a terminal distance at most three. For every input neighbor and every output neighbor of \(m\), the two terminal edges and the two edges to \(m\) give a path of length four. The distance formula forces their labels to agree. Fixing a neighbor on each side in turn shows that *all* neighbors have that one label \(j\). Only one port was selected per terminal, so there is exactly one neighbor on each side and \(m\in H_j\). Deleting \(m\) now gives two trees, one on each side, rooted at the ports formerly joined to \(m\). No branch can change sides because opposite ports have no connecting edge.

4. **Products in the exponential.** In a product of mixed Fourier monomials indexed by \(a=1,\ldots,b\), let \(n_a\) count the touched terminals of factor \(a\). The final characters multiply by adding charges modulo three. The final active terminals must belong to the union of the touched sets, whence
   \[
          \sum_a k_a\ \ge\ 2\sum_a n_a
               \ \ge\ 2\,|\text{union of touched terminals}|
               \ \ge\ 2s(\alpha)+2s(\gamma).
   \]
   Equality forces every factor to have the tree form above, the touched sets to be disjoint **on each side separately**, and their union to consist exactly of the final active terminals. For such a tree each touched terminal has one edge, carrying a nonzero character in every edge-character expansion. The mixed projection therefore keeps its entire multilinear coefficient. Conversely disjoint trees of this form with the specified terminal charges give terms at exactly this degree, with weights computed below, possibly zero. Their root labels are distinct. The midpoint lists ensure distinct centers, and uniqueness of the terminal of a port ensures no shared port. There is no restriction on unselected edges of the ambient graph. The \(b!\) orderings of these distinct factors cancel \(1/b!\) in the exponential. The empty product contributes 1 only at the two zero strings in degree zero.

We have proved \(\operatorname{ord}_u D_{\alpha\gamma}\ge 2s(\alpha)+2s(\gamma)\), taking the order of zero as infinite. Define the leading matrix by
\[
 L_{\alpha\gamma}=[u^{2s(\alpha)+2s(\gamma)}]D_{\alpha\gamma}.
\]
The bound need not be attained in each entry. To decide nonsingularity we now compute the sum of all terms at the bound.

#### Weights of the trees

The logarithm matters for trees with branching ports. We derive its coefficients to make the multiplicities and signs explicit. For a finite nonempty indexed family of variables \(X_i\), define
\[
 \kappa(X_i:i\in B)=
 \left[\prod_{i\in B} z_i\right]\log {\mathbb E}\prod_{i\in B}(1+z_i X_i).
\]
Exponentiating and taking this square-free coefficient gives
\[
 {\mathbb E}\prod_{i\in B}X_i
   =\sum_{\pi\ \mathrm{partition\ of}\ B}
       \prod_{C\in\pi}\kappa(X_i:i\in C).
 \tag{1}
\]
Indeed the factors contributing to the coefficient have disjoint nonempty index sets covering \(B\), and their orderings cancel the exponential factorial. The one-block term has coefficient 1, so (1) determines the cumulants recursively. In particular each is multilinear, by induction on \(|B|\).

For a fixed equality tree, expand each edge into its two possible charges, choosing opposite signs at its endpoints. The monomial is square-free, so by multilinearity we may compute its logarithmic coefficient separately for each such assignment. Terminal characters factor out as deterministic scalars. For the internal spins let \(X_{ve}\) denote the character at endpoint \(v\) of edge \(e\). We claim that the remaining coefficient is
\[
              \prod_{v\ {\rm internal\ in\ the\ tree}}
                 \kappa(X_{ve}:e\ni v).
 \tag{2}
\]
Here the variables in each local cumulant use one uniform spin. In the edge cumulant the variable indexed by \(e\), after the terminal scalars are removed, is \(\prod_{v\in e\cap U}X_{ve}\).

To see this, take any nonempty subset \(B\) of the tree edges. Its joint edge moment is a product of vertex moments by independence of the spins. Expand each vertex moment by (1), partitioning the incidences at that vertex. Link two edges of \(B\) whenever their incidences lie in a common block, and take the resulting connected components on the edge set. The product of local cumulants factors over these components. Conversely for any partition of \(B\) into components, choosing local partitions that connect each component internally and taking their union at every vertex gives exactly one such system with these components. This remains true if components touch the same vertex through separate blocks. Consequently the edge moment obeys (1) with the sum over connected systems in place of the edge cumulant. Uniqueness in (1) identifies these sums with the logarithmic coefficients. For the full tree a split into two blocks at any vertex would separate the edges in those blocks, since the branches at that vertex have no other path between them. Taking one block at every internal vertex does connect all edges, as terminals are leaves. This proves (2).

For a uniform spin \(c\) the moment of characters with charges \(q_i\) is \([\sum_i q_i=0\bmod 3]\). Thus all local cumulants are real and unchanged by simultaneous sign reversal, by (1). A cumulant vanishes unless the charges sum to zero. Indeed shifting \(c\) by one preserves the law and multiplies the cumulant by \(\chi(\sum_i q_i)\) by multilinearity. For two nonzero charges the single moments vanish, so their cumulant is 1 for opposite charges and 0 otherwise.

Use the following common convention on either side to evaluate a rooted tree. Orient all edges from the terminals toward the center, including the last edge from the root port. Assign to an oriented edge a nonzero charge at its tail and the negative at its head. On input the terminal charges are \(\alpha_j\). On output calculate with \(\gamma_j\) in the same convention, then reverse all signs to obtain the required conjugate output characters. This leaves (2) at the output ports unchanged. At a port the charge on the edge to its parent must equal the sum of its terminal charge and the incoming charges from its children, modulo three. This recursively determines all charges. A zero required on an edge gives weight zero, since only nonzero charges occur in the expansion. Otherwise multiply the local cumulants at the ports. Call the charge sent by the root port the transmitted charge. If the two transmitted charges in this convention are \(r,r'\), the actual charges at the center are \(-r,r'\). Its factor is therefore \([r=r']\). In particular a single port attached to its terminal and center transmits the terminal charge with weight 1.

#### A common indexing of the two forests

For a side \(\sigma\) and terminal string \(\lambda\in\mathcal S_\Omega\), define \(F^\sigma_{\lambda;(q,m)}\) as follows. Here \(q\in\mathcal S_\Omega\) is a root string, and \(m=(m_j)_{j\in S(q)}\) chooses one \(m_j\in H_j\) for each root.

* Choose one port from \(\mathcal P_j^\sigma\) for each \(j\in S(\lambda)\), and no others. Include the corresponding terminal edges.
* Choose a forest on these ports using edges of their port graph. Each component must have exactly one label in \(S(q)\), its root. Every label in \(S(q)\) must occur. Attach its port by an edge to \(m_j\), requiring that incidence to exist.
* Sum the products of the port weights in (2) over these choices, requiring transmitted charge \(q_j\) at each root. Infeasible choices give zero. The empty forest has weight 1 with the empty root specification.

A pair of forests with the same \((q,m)\) glues uniquely at the specified centers. The two port sets do not intersect, no center is a port and different roots have different centers. Each glued component is a tree because it joins two trees by their root edges to a new vertex. Conversely removing the centers of any equality family recovers exactly these forests. For a component with \(n\) terminals the two port trees have \(n-2\) edges in total. The two center edges and the \(n\) terminal edges bring its degree to \(2n\), as required. Together with the exponential count and the center factors this proves the exact identity
\[
        L_{\alpha\gamma}=\sum_{q,m}
                  F^-_{\alpha;(q,m)} F^+_{\gamma;(q,m)} .
 \tag{3}
\]
We next reduce (3) to one Gram matrix. The two full port graphs can differ, so their two factors in (3) must be kept separate.

#### The triangular output factor on the straight part

Write \(\alpha=(a,b)\), \(\gamma=(c,d)\) and \(q=(r,p)\) on \(V,T\) respectively. For roots in \(V\) the midpoint is forced, so from now on \(m\) records only the choices for \(p\). Let \(P^\sigma_{b;(p,m)}\) denote the forest sum on the port graph restricted to labels in \(T\), using only turning terminals, with exactly the same rules. Let \(C_{c,r}\) be the output forest sum restricted to \(V\) with root string \(r\). The only possible root route there is via \((1,i,w)\) to \((0,i,w)\), even when a second port exists at that terminal.

There are no output port edges between \(V\) and \(T\), so splitting into these two forests and taking their union are inverse operations. The port weights multiply and the midpoint choices are independent. Hence
\[
 F^+_{(c,d);(r,p,m)}=C_{c,r}P^+_{d;(p,m)}.
\]
Both indices of \(C\) range over \(\mathcal S_V\). A nonzero entry requires \(S(r)\subseteq S(c)\). For equal cardinalities the supports must agree and every active port must be a root. Each component then has one port, the route just specified is unique, and the charge rule gives \(r=c\) with weight 1. Ordering both indices by increasing support size, with the same tie order, makes \(C\) unit lower triangular.

Define a square matrix with the output \(V\)-index now recording roots by
\[
 \widetilde L_{(a,b),(r,d)}
     =\sum_{p,m} F^-_{(a,b);(r,p,m)}P^+_{d;(p,m)} .
\]
Substitution into (3) gives, entry by entry,
\[
 L_{(a,b),(c,d)}=\sum_r\widetilde L_{(a,b),(r,d)}C_{c,r},
 \qquad L=\widetilde L(C^{\mathsf T}\otimes I_{\mathcal S_T}).
 \tag{4}
\]
The right factor is block upper triangular in the \(V\)-index with identity diagonal blocks. Thus \(L\) and \(\widetilde L\) have the same determinant.

#### The triangular input factor for trees rooted on the straight part

Every input root marked by \(V\) requires that very label in the input support, so \(\widetilde L_{(a,b),(r,d)}=0\) unless \(S(r)\subseteq S(a)\). Group rows by \(S(a)\) and columns by \(S(r)\), using the same ordering of subsets of \(V\) by increasing size. Distinct subsets of equal size give zero blocks. This is block lower triangular, with a square diagonal block \(K_D\) of size \(2^{|D|}3^{|T|}\) for each common support \(D\subseteq V\). We prove each such block invertible.

In \(K_D\), every active input label in \(V\) is a root. Its component may contain turning labels, but it cannot contain another label of \(V\), since each component contains exactly one root. Remove all components with a root in \(D\). Erase from \(b\) the charges of precisely the turning labels in the removed components, producing \(b'\). Write \(b'\preceq b\) if \(b'_j\in\{0,b_j\}\) for every \(j\in T\).

Define \(A^D_{(a,b),(r,b')}\) to be zero unless \(b'\preceq b\), and otherwise the sum of the weights of just the removed components. More explicitly, use the input forest rule on the active labels
\[
                 D\ \cup\ (S(b)\setminus S(b'))
\]
with their original charges, roots exactly \(D\), transmitted charges \(r\) and the forced vertical midpoints. This definition makes sense independently of the remaining trees. Both \(a\) and \(r\) range over the strings on \(V\) of support exactly \(D\), and \(b,b'\) over \(\mathcal S_T\). Thus \(A^D\) is square. Order by the size of the turning support. Equality of these sizes and \(b'\preceq b\) imply \(b'=b\). Then every removed component is a singleton with its unique input port \((-1,i,w)\) incident to the forced midpoint. This gives exactly \([a=r]\). Consequently \(A^D\) is unit lower triangular.

The remaining input forest uses only turning ports and has string \(b'\). Conversely any forest counted by \(A^D\) and any turning forest on \(b'\) can be united. The chosen terminal sets are disjoint, hence the ports are disjoint, and the vertical and turning midpoint lists do not intersect. Edges between these two forests in the ambient graph are simply unselected. Thus no choice in one sum constrains the other. The port products factor, giving
\[
 F^-_{(a,b);(r,p,m)}
     =\sum_{b'\preceq b} A^D_{(a,b),(r,b')}P^-_{b';(p,m)}
       \qquad (S(a)=S(r)=D).
\]
In particular, defining
\[
 B_{b',d}=\sum_{p,m}P^-_{b';(p,m)}P^+_{d;(p,m)},
\]
we obtain
\[
 (K_D)_{(a,b),(r,d)}
      =\sum_{b'} A^D_{(a,b),(r,b')} B_{b',d},
 \qquad K_D=A^D\big(I_{2^{|D|}}\otimes B\big).
 \tag{5}
\]
Here the tensor factor acts as the identity on the vertical charge string. All matrix identities use the indicated labels, with simultaneous row and column permutations when changing the order.

#### The turning Gram matrix and the determinant

The reflection of the restricted port graphs described above preserves each label, sends every permitted forest to an output forest with exactly the same root and midpoint specifications, and is its own inverse. The common orientation convention and sign reversal preserve every local weight. Consequently \(P^-=P^+=P\) as real matrices and
\[
                              B=PP^{\mathsf T}.
\]
For every \(p\in\mathcal S_T\) retain the column using \(m_j=(0,0,w)\) at each root \(j=(0,w)\), including the empty column specification for \(p=0\). These \(3^{|T|}\) columns form a square submatrix \(P_0\). Its entry at \((b,p)\) vanishes unless \(S(p)\subseteq S(b)\). At equal sizes all ports must be roots, and the midpoint incidence list permits exactly the single port \((-1,0,w)\) on input at each root. The singleton rule gives \([b=p]\). Hence \(P_0\) is unit lower triangular in support order. For any nonzero real vector \(v\),
\[
 v^{\mathsf T}Bv=\|P^{\mathsf T}v\|_2^2
             \ge \|P_0^{\mathsf T}v\|_2^2>0 .
\]
This proves positive definiteness regardless of the signs of branching cumulants.

By (4), block triangularity and (5),
\[
 \det L=\prod_{D\subseteq V}(\det B)^{2^{|D|}}
        =(\det B)^{3^{|V|}}>0 .
\]
Indeed \(A^D\) has determinant 1, and \(I_{2^{|D|}}\otimes B\) is a direct sum of \(2^{|D|}\) copies of \(B\). The exponents sum to \(\sum_{D\subseteq V}2^{|D|}=(1+2)^{|V|}\). For \(V=\varnothing\) the straight-part matrix is \((1)\), the only subset is empty, and \(L=B\). All arguments use finite sets with no upper bound on any side length.

Finally extracting \(u^{2s(\alpha)}\) from row \(\alpha\) and \(u^{2s(\gamma)}\) from column \(\gamma\) of the Fourier coefficient matrix leaves a power-series matrix with constant term \(L\). Its determinant is a unit. Undoing the basis change, row and column normalizations and scalar factors preserves the resulting order. Each of the \(N\) coordinates is active in exactly \(2\cdot3^{N-1}\) strings, so
\[
 \operatorname{ord}_{t=1}\det M_{\rm raw}
     =4\sum_{\alpha\in\mathcal S_\Omega}s(\alpha)
     =8N3^{N-1}.
\]
For \(N=1,2,3\) this gives \(8,48,216\). Every raw matrix entry is a finite sum of monomials \(t^j\) with integer coefficients. The determinant is therefore a nonzero integer polynomial, which cannot vanish at a transcendental \(t\). This argument applies to every finite split and turn at the same \(t\). Since all fixed exterior spins have color 0, relabeling the summed spins by \(J\) proves equivariance, and the inverse intertwines the same actions.

### Spanning the top weights

We finish the cap spanning lemma. The matrix \(K\) has eigenvalues \(t+2,t-1,t-1\), all nonzero.

Route the section to isolated single sites as above. Every straight step is a tensor power of \(K\) with positive diagonal factors. On a flat rectangular portion, an odd side neighbor touches just one section site and its remaining neighbors are fixed. Inside each split we have proved invertibility even with the corner corrections. The separating sections give matrix multiplication in series and tensor products on disjoint branches by summing over the shared spins. Each factor for a section itself is assigned exactly once. We therefore have an invertible equivariant map from weights on the array of isolated terminals to weights on the original section. Its common factors do not depend on the choices still to be made beyond those terminals.

At an isolated even terminal, the two stops described above give a basis of the two-dimensional space \(E\) of functions invariant under \(J\) on a single spin. Indeed, summing the next odd spin gives the operator
\[
 Q=K\,\operatorname{diag}\big(K(c,0)^{2d-2}\big)_{c=0,1,2}\,K .
\]
The first choice gives \(Q{\bf1}_{\{0\}}\) and the second gives \(Qv\), with \(v\) a strictly positive invariant vector obtained from the extra even spin's remaining neighbors. The same positive diagonal at the terminal can multiply both. Invertibility proves independence.

For a pair joined by a path, the two-site weight is a nonsingular matrix by the straight transfers and the last-turn case of the split calculation (read in either direction). It is \(J\)-invariant under simultaneous action. Write \(s={\bf1}_{\{1\}}-{\bf1}_{\{2\}}\). This matrix has a decomposition in
\[
 (E\otimes E)\ \oplus\ \mathbb R(s\otimes s).
\]
Its second component is nonzero, since otherwise it annihilates \(s\). For any even subset of terminals, pair those terminals and use the independent single choices elsewhere. The weight factors by pairs and singles. Expanding the paired functions gives a nonzero coefficient of the product of \(s\) on the entire chosen subset, and all other terms have fewer such factors. Starting from the all-single choices and subtracting lower terms inductively gives all products with an even number of \(s\)'s and arbitrary single factors in \(E\) elsewhere. These span precisely the invariants under simultaneous \(J\). All subtractions concern a real linear span. Individual domain weights remain strictly positive.

## Finite slab comparison

Write \(m=d-1\). Assume for contradiction convergence on all admissible sequences. Taking one exhaustion on even indices and a second on odd indices implies a common local limit \(\mu\). For each real cylinder function \(f\), define
\[
  \epsilon_f(n)=\sup_{\Lambda\supseteq[-n,n]^d}
       |\mathbb E_\Lambda f-\mu f|
\]
over admissible domains. Then \(\epsilon_f(n)\to0\), since otherwise a violating sequence can be selected. Domains for all radii are given below.

Take the slab core \(R=[-H,0]\times[-L,L]^m\), with \(H\) even, and a seam \(h\) at an even height \(-H+2\le h\le-2\), meaning that the positive side is \(x_1\ge h\). Adjoin all sites at graph distance one from \(R\) whose parity is forbidden for exterior sites at that height. Any neighbor of an adjoined site outside \(R\) either has allowed parity or crosses the seam. In the latter case it too is at distance one from \(R\), so if forbidden it has been adjoined. The complement is connected since each surviving first-shell site steps out to the connected distance-at-least-two exterior. Translation by \(-h e_1\) makes these usual admissible domains. Different seams affect only a side strip of \(O_H(L^{m-1})\) sites and incident edges. All cap constructions above the top away from these sides are identical at each seam.

### Top weights and observable inversion

For the unmodified top, integrate out the odd sites in the first shell above \(R\). Away from the sides, these are mutually nonadjacent and give the factor at top site \((0,i)\) with color \(a\)
\[
 b_i(a)=\begin{cases}K(a,0)& (1,i)\ \text{even},\\
 \sum_c K(a,c)K(c,0)^{2d-1}& (1,i)\ \text{odd}.\end{cases}
\]
These factors are positive and \(J\)-invariant.

For any \(J\)-invariant real function \(G\) supported on a finite set of core sites away from the sides, eliminate one site of lowest height \(k<0\) at a time. Let its color be \(z\) and the color directly above it \(a\). Given the other spins, the conditional weights of \(a\) are \(K(a,z)w(a,r)\), with \(r\) including its horizontal and upper neighbors or the top factor. Here \(w>0\) uses only sites of height at least \(k+1\), and \(w(Ja,Jr)=w(a,r)\). Allowing extra spectator variables in \(r\), solve for \(G'(a,r)\) in
\[
 \sum_a K(a,z)w(a,r)G'(a,r)=\sum_a K(a,z)w(a,r)G(a,z,r)
 \qquad\text{for every }z .
\]
The matrix \(K^{\mathsf T}\operatorname{diag}(w)\) is invertible since \(K\) has eigenvalues \(t+2,t-1,t-1\). Conditional expectations show \(E_hG'=E_hG\). Uniqueness preserves \(J\)-invariance. Each step introduces new sites only above \(k\), so the elimination terminates with a \(J\)-invariant function \(F\) of a finite set \(A\) of top-layer spins. The same identities hold with any extra observable as multiplier if its support lies strictly below the sites being resampled. The support sizes and coefficients depend on \(G,d,t\), independently of the seam and total slab thickness once the support fits. They also work with any cap changes outside a sufficiently large fixed buffer.

### Attaching the rectangular shaft without enclosing exterior sites

Choose a transverse rectangle \(D\) containing \(A\) at distance at least four from its exterior, all side lengths at least five. Write \(\partial_{\rm in}D\) for sites of \(D\) adjacent to \(D^c\), and take
\[
  B=D\setminus\{i\in\partial_{\rm in}D:(2,i)\ \text{even}\}.
\]
Add the sites of \(B\) at heights 1 and 2 and of \(D\) from height 3 through the straight shaft of the cap spanning lemma, followed by the continuation in that lemma. As always, include every odd neighbor of every newly free even site. These additions are connected to the core. At height 1 every odd site near the shaft already belongs to the unmodified shell. At height 2 all neighbors in the same layer of each free even site lie in \(B\), since each such even site is strictly inside \(D\) and all its neighbors there are odd. Each height-3 even site lies over \(B\) because \(D\setminus B\) has odd parity at height 3. Therefore no height-2 odd sites outside \(B\) are added. All newly required odd sites at the sides of the straight shaft above height 2 have horizontal distance one from \(D\) and touch a single site of that rectangle.

This also checks the complement at the junction. A remaining exterior site at height 1 near the shaft is even and lies outside \(D\), since \(D\setminus B\) has odd parity there. It steps up to an exterior odd site at height 2. A site of \(D\setminus B\) at height 2 steps laterally outward to an exterior odd site outside \(D\). The whole exterior at height 2 outside \(D\) is available for escape. At each higher layer of the straight shaft any remaining site outside \(D\) escapes laterally in a coordinate pointing away from \(D\). Together with the connected exterior in the cap construction this leaves no bounded exterior component. For several copies take disjoint transverse boxes containing their entire projections with at least twelve sites of margin, separated from one another and from the sides. Every local escape path need only reach the clear boundary of its box above height 1, whence it can go vertically to infinity. The unmodified sides and bottom still escape outward as before. All new exposed neighbors are even with pin 0.

By the cap spanning lemma the continuation weights span every \(J\)-invariant function on a fixed rectangular section of the shaft. This span propagates down to \(D\) at height 3. Indeed after summing out the odd fringe at each layer, the transfer consists of \(K^{\otimes D}\) and positive diagonal factors for within-layer edges and the fringe. These commute with \(J\) and have inverses commuting with \(J\). At height 3, the vertical edges down to \(D\setminus B\) end at pinned 0 and similarly give positive diagonal factors. After absorbing all these factors, summing the height-3 spins over \(D\setminus B\) maps onto all \(J\)-invariant functions on \(B\) (extend a desired function constantly there and divide by \(3^{|D\setminus B|}\)). The remaining vertical transfer is \(K^{\otimes B}\). The next layer transfer is of the same form, with any pins and internal edges again giving positive diagonal factors. Thus all real \(J\)-invariant weights on \(y=\sigma_{1,B}\) are available by linear combination after absorbing the within-layer edges inside \(B\) and all factors independent of the core spins \(x=\sigma_{0,\cdot}\) and the height-1 odd spins outside \(B\).

An odd site at height 1 just outside \(B\) can touch both a core site and a peripheral even site in \(B\). In the linear combination impose \(y_i=0\) on every even site in this layer in \(B\setminus A\). The outer odd sites then contribute exactly their baseline factors. For \(i\in B\setminus A\) choose the factor \([y_i=0]\) when even and \(K(y_i,0)^{2d-1}\) when odd. On \(y_A\) choose the unique weight \(w_A\) with
\[
 \sum_{y_A}\prod_{i\in A}K(x_i,y_i) w_A(y_A)
 =F(x_A)\prod_{i\in A} b_i(x_i).
\]
It is \(J\)-invariant by invertibility and symmetry. Any constants from different edge sets are absorbed into the linear coefficients. Write \(W_j\) for the ratio of the modified to baseline top weights after summing the exterior of cap option \(j\), with \(W_0=1\) denoting no change. We have the pointwise identity
\[
 F=\sum_{j=0}^s c_j W_j.
\]
The \(W_j\) are strictly positive bounded local \(J\)-invariant functions. For fixed \(G\) all identities hold for every horizontal translate in \((2\mathbb Z)^m\) with the same coefficients.

### Averaging the seam comparison

For fixed \(H\) we claim that there are probability laws \(\nu_{H,h}\) on the infinite core slab, one for every seam \(h\) above, with identical expectations on all \(J\)-invariant cylinder functions. They are obtained by local limits of positive mixtures of finite-domain laws, averaging the observation point over horizontal translates by \((2\mathbb Z)^m\). The cap density tends to zero in these limits. In particular the limiting local resampling rules at the top use exactly the baseline factors \(b_i\). The laws are invariant under these horizontal translations.

First fix any finite list of test functions \(G\) of the indicated type. Use a common list of cap options containing those required for every test. Choose a fixed radius \(r\) large enough to enclose all transverse supports, cap projections, buffers for observable elimination and the margins required for disjoint additions. At centers
\[
 I_L=(2\mathbb Z)^m\cap[-L+\lfloor\sqrt{L}\rfloor,L-\lfloor\sqrt{L}\rfloor]^m
\]
allow one cap of any type \(1,\ldots,s\) or none. Require distinct occupied centers to be at sup distance greater than \(2r\). For large \(L\) every choice is admissible. A cap of type \(j\) has activity \(\lambda_j\in[\eta,2\eta]\) with \(\eta>0\). Let \(Z_h(\lambda)\) be the sum of the actual partition functions over these choices with each multiplied by the product of its activities. Write \(E_{h,\lambda}\) for expectation over choices and spins with these joint weights normalized. There is no sign change of probabilities in this construction.

For each fixed choice, for fixed spins on the common free sites, the two seams \(h,h'\) differ only in \(O_H(L^{m-1})\) side sites and incident edges. Each remaining spin has at most three choices and each edge weight is between \(t\) and 1. Therefore
\[
 \left|\log Z_h(\lambda)-\log Z_{h'}(\lambda)\right|
 \le C_H L^{m-1}.
\]
The same bound applies before and after summing the choices since their activity factors coincide for the two seams.

Let \(B_i^0\) mean that there is no occupied center within sup distance \(2r\) of \(i\), including \(i\) itself. A superscript or subscript \(i\) on a local observable denotes its horizontal translate. Differentiating the finite positive polynomial and deleting the marked cap gives exactly
\[
 \partial_{\lambda_j}\log Z_h
 =\sum_{i\in I_L} E_{h,\lambda}\!\left[{\bf1}_{B_i^0} W_{j,i}\right].
\]
Indeed, for unoccupied configurations with a clear buffer the ratio of core weights upon insertion is precisely \(W_{j,i}\). The same deletion bound at one site gives the probability of type \(j\) there at most \(2\eta\|W_j\|_∞\). Hence \(P_{h,\lambda}((B_i^0)^c)\le C\eta\), with \(C\) depending on the fixed list and \(r\), independent of \(L\).

Average uniformly over the parameter box and divide by \(|I_L|\). The fundamental theorem of calculus in \(\lambda_j\) bounds the absolute value of the averaged derivative difference per center by \(2C_H L^{m-1}/(\eta |I_L|)\). For each test, conditional on any cap choice with \(B_i^0\) true, the elimination identity applies at \(i\). Thus
\[
 E_{h,\lambda}[{\bf1}_{B_i^0}G_i]
 =\sum_{j=0}^s c_j E_{h,\lambda}[{\bf1}_{B_i^0} W_{j,i}].
\]
The \(j=0\) term differs from \(c_0\) by at most \(C|c_0|\eta\). Removing the indicator on the left costs at most \(C\eta\|G\|_∞\). It follows that, after averaging over centers and parameters, the expectations of \(G\) at any two seams differ by at most
\[
 C_G\left(\eta+\frac{L^{m-1}}{\eta |I_L|}\right)
\]
for finite constants at fixed \(H\) and fixed list.

Exhaust a countable spanning list of invariant cylinder functions, for example sums of indicators of a cylinder and its \(J\)-image. At stage \(q\) use its first \(q\) terms. First take \(\eta\) sufficiently small and then \(L\) sufficiently large that every displayed comparison error is below \(1/q\) and the probability of a cap projection box, including its prescribed margin, intersecting the radius-\(q\) transverse box about the chosen center is below \(1/q\). This last requirement follows by the same deletion bound over a finite neighborhood. Require also \(L\to∞\) with the center margin tending to infinity. Extract a common subsequential local limit of the averaged laws for the finitely many seams, using any extension beyond the finite core. This proves the claim. Translation invariance follows by shifting the summation index in the center average, whose relative boundary tends to zero for every fixed translation in \((2\mathbb Z)^m\). The local conditional identities against cylinder tests pass to the limit since cap influence on the local specification disappears off the events just bounded.

In fact the laws \(\nu_{H,h}\) agree on all cylinder functions. Given any such function \(U\), choose an even site \(b\) at height \(-H\) outside its support. Its lower neighbor is fixed to color 1 and its other neighbors are free sites of the slab. For their colors \(r\), let \(P_r(a)\) be the local conditional probability at \(b\), and let \(Q_r(a)\) be the analogous probability with lower pin 2. Their likelihood ratio is a constant times \(t^{D(a)}\), where \(D(a)=[a=1]-[a=2]\). Thus \(p(r)=P_rD<q(r)=Q_rD\), since
\[
 2\operatorname{Cov}_{Q_r}(D,t^D)=
 \sum_{a,a'}Q_r(a)Q_r(a')(D(a)-D(a'))(t^{D(a)}-t^{D(a')})<0.
\]
Define \(u(a,r)=(2D(a)-p(r)-q(r))/(p(r)-q(r))\).
Then \(P_ru=1,\ Q_ru=-1\), and \(u(Ja,Jr)=-u(a,r)\) since \(p(Jr)=-q(r)\) and \(q(Jr)=-p(r)\). Therefore
\[
 \tfrac12(U+U\circ J)+\tfrac12(U-U\circ J)\,u
\]
is \(J\)-invariant with the same expectation as \(U\) in each of the slab laws. Denote the common law by \(\nu_H\).

### The half-space identity

Take a subsequential local limit \(\nu\) as even \(H\to∞\) on the core half-space \(x_1\le0\). It has the transverse invariances above, the usual Gibbs resampling rule strictly below the top, and the baseline factors at height 0.

For a cylinder function \(f\) on the whole lattice let \(f^{(n)}\) be its translate by \(-ne_1\), for even \(n\) large enough that its support lies strictly below the top. For any fixed cap option with multiplier \(W\) (including \(W=1\)), one has
\[
 \left|\nu(W f^{(n)})-\nu(W)\mu f\right|\le \epsilon_f(n)\nu(W).
 \tag{*}
\]
To see this, fix \(n\) and \(H\ge 2n+2\), and use the slab limit corresponding to seam \(-n\). In its approximating mixture condition on each cap configuration and chosen observation center. If no cap lies in a fixed buffer large enough for this option, adding the option multiplies the core weights by \(W\). Even if this option was not in the approximating list, it defines an admissible domain by disjointness. The clear-buffer requirement can here mean that all existing cap boxes, enlarged to include their margins, miss the fixed buffer. Its probability tends to one by the choice of the diagonal sequence. Translating the seam and center to the origin now yields a domain containing the radius-\(n\) cube for large \(L\). The conditional expectation of \(W f^{(n)}\) therefore differs from that of \(W\) times \(\mu f\) by at most \(\epsilon_f(n)\) times the expectation of \(W\). The omitted events contribute a vanishing error by boundedness. Reweighting applies to each fixed domain before averaging, so the inequality does not require the mixture weights to remain unchanged under insertion. This gives the inequality for the common \(\nu_H\), hence also for \(\nu\) as \(H\to∞\) with \(n\) fixed.

Finally for every fixed \(J\)-invariant local function \(G\) in the half-space, the inversion above, now using the resampling rules of \(\nu\), gives
\[
 \nu(G f^{(n)})=\sum_j c_j\,\nu(W_j f^{(n)}),\qquad
 \nu(G)=\sum_j c_j\,\nu(W_j)
\]
for all sufficiently large even \(n\). Indeed the lower observable lies below every resampled site. The fixed coefficients are independent of \(n\). By (*) we conclude
\[
 \lim_{n\to∞,\ n\ {\rm even}}\nu(G f^{(n)})=\nu(G)\,\mu f .
\]
The same formula holds for bounded measurable \(J\)-invariant \(G\) by approximation in \(L^1(\nu)\) by invariant local functions. To justify the approximation even when \(\nu\) is not \(J\)-invariant, first approximate by cylinder functions in \(L^1((\nu+J_*\nu)/2)\) and then symmetrize.

## A common pattern deep in the half-space

Let \(\nu\) be the law just obtained on \(x_1\le0\). Depth \(n\) means the layer \(x_1=-n\). We use its transverse stationarity under \((2\mathbb Z)^{d-1}\) and the ordinary Gibbs specification at strictly positive depths. Write \(U^{+r}\) for the closed distance-\(r\) neighborhood in the nearest-neighbor lattice and \(U^+=U^{+1}\). Denote by \(D(U)\) the set of both endpoints of all edges crossing from \(U\) to its complement. Connectivity uses nearest neighbors except when we specify the graph \(G_2\) joining vertices at distance one or two.

Write \(\mathcal P\) for the set of dominant patterns. The six dominant patterns \(P=(A,B)\) partition the colors into nonempty classes assigned to even and odd sites respectively. Write \(\mathbb P_{S,P}\) for the finite measure on \(S\) using its internal edges and constraining its inner vertex boundary to the pattern, and \(\mu_P\) for its infinite-volume limit. The following bulk estimates from PS apply with constants depending on the fixed model. They concern the inner boundary constraint just defined. No estimate for an interface law is assumed.

* By PS Theorem 2.2 the six limiting laws are distinct Gibbs states invariant under every parity-preserving lattice automorphism. By Lemma 10.7, if a rectangular window \(F\) and its radius-\(r\) neighborhood are inside two domains, the total variation distance on \(F\) between the two finite pattern laws for the same \(P\) is at most \(|F|e^{-a r}\) for some \(a>0\) and \(r\ge1\).
* By PS Lemma 10.8, for a fixed finite \(F\) and a box \(V\) containing \(F^{+2r}\), the distance between the joint marginal on \(F,V^c\) and the product of the two marginals is at most \(|F|e^{-a r}\), decreasing \(a\) if needed. This holds for the pattern law on any larger domain, restricting the exterior test to its sites, hence for \(\mu_P\) by passage to the limit on cylinder events. This implies mixing of local observables.
* We also use PS Proposition 10.1 on the interface sites defined next.

### Summability of interfaces reaching the wall or infinity

Extend the coloring arbitrarily across the wall. Use the set \(Z_*\) of PS (94)–(95). Explicitly, let \(S_P\) be the sites with color in their prescribed class. Let \(T_P\) be the sites on the sublattice assigned two colors whose neighbors all belong to \(S_P\). Put \(Z_P=T_P^+\) and \(Z'_P=(T_P\setminus S_P)^+\). The set \(Z_*\) consists of all sites belonging to zero or to several \(Z_P\), together with the union over \(P\) of \(D(Z_P)\cup Z'_P\). Membership uses only the coloring within distance three. Away from \(Z_*\) each vertex belongs to a unique \(Z_P\) and is in its pattern. Two adjacent vertices outside \(Z_*\) have the same such \(P\).

Set \(Z=Z_*\cup\{x_1\ge-4\}\), and let \(I\) be the union of its infinite \(G_2\)-components. This includes every component reaching the strip, and the arbitrary extension has no effect. We claim that for each \(y\in\mathbb Z^{d-1}\),
\[
 \sum_{n\ge1}\nu((-n,y)\in I)<∞. \tag{S}
\]

Take the integer rectangle \(B=[-N-7,-8]\times[-L,L]^{d-1}\), of depth length \(N\ge1\), and let \(R\) enlarge it by three layers on every face. Put \(V=\{v\in B:\operatorname{dist}(v,B^c)\le2\}\). Every point of \(I\cap B\) has a \(G_2\)-path in \(Z_*\cap B\) to \(V\), by stopping just before the first exit from \(B\). Let \(K_B\) count all points of \(Z_*\cap B\) so connected to \(V\). It is measurable on \(R\).

Compare to \(\mathbb P_{\Lambda,P}\) for any fixed pattern, where \(\Lambda\) enlarges \(R\) by one more layer on every face. Given the exterior of \(R\), both measures have the ordinary Potts specification in \(R\). For two arbitrary exterior assignments the ratio of the conditional probabilities of any given coloring in \(R\) is at most \(t^{-2|\partial R|}\), where \(\partial R\) denotes the crossing edges. Indeed the product of crossing weights lies in \([t^{|\partial R|},1]\) and normalization costs at most the same factor. This comparison persists upon averaging the two exterior assignments.

Specifically, PS Proposition 10.1 bounds the probability, under the single-pattern law on \(\Lambda\), that at least \(k\) sites of \(Z_*\) lie in components of \(Z_*^{+5}\) which are infinite or disconnect some vertex in \(V\subseteq\Lambda\) from infinity, by \(2^{|V|}e^{-a'k}\) for some \(a'>0\). The coloring outside the comparison domain is extended in the boundary pattern as in PS. The count \(K_B\) needs only the interior.

In the PS comparison measure, every vertex counted by \(K_B\) lies in \(Z_*\cap Z_*^{+5}(\sigma,V)\) in the notation preceding PS Lemma 5.1. A path with steps of length at most two lies in one connected component after thickening the interface by five. That component contains a vertex of \(V\) and hence meets every path from that vertex to infinity, as in the application of Proposition 10.1 in PS Lemma 10.12. Thus PS Proposition 10.1 and the preceding comparison give, with \(a'>0\),
\[
 \nu(K_B\ge k)\le\min\{1,t^{-2|\partial R|}2^{|V|}\exp(-a'k)\}.
\]
Summing the bound, first up to the point where its exponential term drops below one and then by a geometric series, gives
\[
 \mathbb E_\nu |I\cap B|
 \le C\big((2L+1)^{d-1}+N(2L+1)^{d-2}\big)
\]
with \(C\) independent of \(N,L\). For each fixed \(y\), its orbit under transverse translations by \((2\mathbb Z)^{d-1}\) occupies an asymptotic fraction \(2^{-(d-1)}\) of the transverse box. Restrict the expectation on the left to that orbit, divide by \((2L+1)^{d-1}\), and let \(L\) tend to infinity with \(N\) fixed. This bounds \(\sum_{n=8}^{N+7}\nu((-n,y)\in I)\) independently of \(N\), proving (S).

### A common collar and its conditional law

Call \(S\) collared for \(P\) if \(D(S)\subseteq S_P\). Suppose a finite nonempty connected \(U\) satisfies \(U^{+2}\cap I=\varnothing\). Following PS Proposition 10.13, let \(W\) be the \(G_2\)-component containing \(U\) in \(U\cup Z\). Every component of \(Z\) entering \(W\) has a vertex within distance two of \(U\). Only finitely many such components occur and each is finite. All vertices of \(W\) are at distance greater than two from the strip, since any closer vertex of \(Z\) belongs to \(I\). Also \(W^{+2}\setminus W\) is disjoint from \(Z\).

The set \(W^+\) is connected, as it bridges every step of length two. Fill its finite complementary components to obtain a finite connected and co-connected set \(S\). The strip lies in the infinite complementary component before filling. Thus \(S\) lies strictly inside the half-space. Every edge crossing \(S\) already crossed \(W^+\), whence
\[
 D(S)\subseteq D(W^+)\subseteq W^{+2}\setminus W .
\]
By PS Lemma 4.3, \(D(S)\) is connected. The properties of \(Z_*\) now give one pattern throughout \(D(S)\). This collar encloses all of \(U\), even if \(U\) traverses finite islands.

We next justify conditioning, in the spirit of PS Lemma 10.9. Fix \(P\) and a finite rectangular box \(V'\) at strictly positive depths containing \(U\). Let \(E_P(V')\) be existence of a \(P\)-collared set \(S\) with \(U\subseteq S\subseteq V'\), allowing arbitrary subsets. The union of two candidates is again a candidate, since every crossing edge of their union crosses at least one of them. Thus on \(E_P(V')\) there is a largest candidate \(S_0\).

For fixed \(S\), the event \(S_0=S\) requires a collar on \(S\) and no collar on any strict superset in \(V'\). Union closure makes these tests sufficient. For each such superset \(S'\), all vertices of \(D(S')\) inside \(S\) lie on its inner boundary \(\partial_i S\). Once membership of every vertex of \(\partial_i S\) in the pattern is imposed, their actual colors are irrelevant to those tests. The indicator of \(S_0=S\) therefore factors into the pattern constraint on \(\partial_i S\) and an exterior event that includes the pattern constraint on the outer boundary. Every crossing edge then has weight one, since opposite classes are disjoint. By the Gibbs specification the conditional law inside \(S\) is exactly \(\mathbb P_{S,P}\).

Every finite complementary component of \(S_0\) lies in \(V'\) because \((V')^c\) is connected and infinite. Filling such a component preserves the collar and would violate maximality. Thus \(S_0^c\) is connected. The component \(C\) of \(S_0\) containing \(U\) is co-connected as well, since every other component touches \(S_0^c\). Conditional on \(S_0\), the law on \(C\) is \(\mathbb P_{C,P}\) by factorization over the components.

For any rectangular window \(F\) with \(F^{+r}\subseteq U\), PS Lemma 10.7 and passage of the comparison domain to the whole lattice bound the total variation distance on \(F\) from \(\mu_P\) by
\[
 |F|\exp(-a r),\qquad a>0. \tag{B}
\]
The bound is uniform over the possible \(C\), so it holds conditional on \(E_P(V')\). Exhaust the strictly positive depths by increasing boxes \(V'\) containing \(U\). The same estimate holds conditional on \(E_P=\bigcup_{V'}E_P(V')\) whenever its probability is positive, by passage to the limit in probabilities. We will use these events separately for each \(P\), with no conditioning on the absence of other patterns.

### A local test of the singleton sublattice

Write \(s(P)=1\) if the singleton class is on even sites, and \(s(P)=0\) otherwise. For every \(\epsilon>0\) there is a local function \(h_0\) taking values in \(\{0,1\}\) with \(\mu_P(|h_0-s(P)|)<\epsilon\) for each pattern. Indeed, choose finitely many cylinder indicators separating the six laws. Average each over a large box of even translations. For each law the variances tend to zero by mixing, by separating bounded and large pairwise distances. Choose the nearest of the six distinct expectation vectors with any fixed tie convention and output its singleton label.

Let \(\mathcal H\) be the finite group generated by \(J=(12)\) and the reflection \(x_1\mapsto-1-x_1\) combined with the color swap \((01)\), denoted by \(R_0\). Every element sends \(\mu_P\) to \(\mu_{gP}\) by the finite-volume definition and convergence. Put \(\chi(g)=1\) if \(g\) preserves parity and \(-1\) otherwise. Set
\[
 h(\sigma)=\frac12+\frac1{|\mathcal H|}\sum_{g\in\mathcal H}
           \chi(g)\big(h_0(g\sigma)-\tfrac12\big).
\]
Then \(0\le h\le1\), \(h\circ J=h\), and \(h\circ R_0=1-h\). Also \(\mu_P(|h-s(P)|)<\epsilon\) because \(s(gP)-\tfrac12=\chi(g)(s(P)-\tfrac12)\). The combined reflection \(R_0\) exchanges the two sides and their pinning rules. It maps admissible exhaustions to admissible exhaustions after a possible shift of the index by one, as the reflected radius-\((n+1)\) cube contains the radius-\(n\) cube. Thus the assumed common limit \(\mu\) is \(R_0\)-invariant and \(\mu h=1/2\).

Choose a centered box \(F\) supporting \(h\) and \(r\ge1\) so that \(|F|\exp(-ar)<\epsilon\). For even depths \(p,q\), join the enlarged windows \((-pe_1+F)^{+r}\) and \((-qe_1+F)^{+r}\) by their axial segment to form \(U\). For all sufficiently large \(p,q\), the probability that \(U^{+2}\) meets \(I\) is at most \(\epsilon\), uniformly in the separation. Indeed the two-neighborhood lies in a tube over a fixed finite set of transverse sites, at depths at least \(\min(p,q)\) minus a fixed constant. Apply (S) and sum these finitely many tails.

Outside this exceptional event some \(E_P\) occurs. Conditional on \(E_P\), (B) gives expected absolute deviations of \(h^{(p)}\) and \(h^{(q)}\) from \(s(P)\) each at most \(2\epsilon\), using invariance of \(\mu_P\) under the even depth translations. For \(0\le u,v\le1\) and \(s\in\{0,1\}\) one has
\[
 0\le u+v-2uv\le \min\{1,|u-s|+|v-s|\}.
\]
Summing the bounds for the six possible collars, even if their events overlap, gives
\[
 \nu\big(h^{(p)}+h^{(q)}-2h^{(p)}h^{(q)}\big)
 \le \epsilon+6\cdot4\epsilon=25\epsilon .
\]
Fix a sufficiently large even \(p\) and send even \(q\) to infinity. The half-space identity with \(f=h\) and \(G=1\) or \(G=h^{(p)}\) makes the left side tend to
\[
 \nu(h^{(p)})+\mu h-2\nu(h^{(p)})\mu h=\tfrac12 .
\]
Taking \(\epsilon<1/50\) contradicts the assumed common limit.

This proves the first conclusion. More explicitly, the set of local limit points as the contained cube grows must contain two different laws. Otherwise compactness would give convergence along every sequence to the unique limit point. Taking domains from the corresponding two subsequences alternately, each large enough for its index, gives the claimed failure of convergence. They can even be chosen successively to contain the preceding domain by enlarging the required cube.

## A convergent admissible sequence with a periodic limit

In fact, the symmetry conclusion can fail even along an exhaustion that converges. The construction of the common slab law \(\nu_H\), its half-space limit \(\nu\), summability (S), and the conditional estimate (B) used no assumption of universal convergence.

Take any local limit \(\rho\) of \(\nu\) viewed at even depths \(n\) tending to infinity. Extend the translated configurations arbitrarily beyond the wall for this purpose. Then
\[
 \rho\le \sum_{P\in\mathcal P}\mu_P
\]
as measures. Indeed for an event on a finite rectangular window \(F\), apply the common collar argument to \(U=(-ne_1+F)^{+r}\). For fixed \(r\) the probability of no collar tends to zero by (S). Summing (B) over the six patterns bounds the probability by the sum of the six bulk probabilities plus \(6|F|\exp(-ar)\) and the probability of no collar. First pass to the local limit and then send \(r\) to infinity. Domination extends from cylinder events by the monotone class theorem.

This \(\rho\) is a limit of positive mixtures of admissible finite-volume laws whose domains contain cubes of radii tending to infinity. Indeed for each such \(n\) first approximate the half-space by a slab of thickness \(H>3n\) from its defining subsequence. Use the representation of \(\nu_H\) at seam \(-n\). Approximate it by the finite mixtures used in the slab comparison, taking the side margin greater than \(n\). Move the observation center at the seam to the origin. Each domain now contains the radius-\(n\) cube, and the parity and pinning rules are exactly those required. Both approximations may have total variation error below \(1/n\) on the radius-\(\lfloor n/2\rfloor\) window about this center, since at each step it is fixed and finite.

Regard each mixture as a probability distribution on laws on the full configuration space, extending the finite-volume spins by their pinned exterior. By compactness pass to a weak limit \(\Pi\) of these distributions. Its barycenter is \(\rho\) by testing cylinder functions. Every law in its support is itself a limit of individual admissible finite-volume laws with radii tending to infinity. Indeed every open neighborhood of a support point has positive probability for all sufficiently late distributions, so choose successively from shrinking neighborhoods. Such limits are Gibbs by the finite-range conditional identities.

For clarity, domination of the barycenter suffices to give periodicity almost surely. Fix a cylinder indicator \(f\), a parity-preserving translate \(f'\) of it, and \(g=f-f'\). Write \(\gamma_L g\) for the expectation under the finite-volume specification in the radius-\(L\) cube given the exterior. Then \(\mu_P g=0\) and
\[
 \int |\gamma_L g|\,d\mu_P\longrightarrow0
\]
for every \(P\). This follows from the mixing estimate of PS Lemma 10.8, taking its inner set to contain both supports and passing the ambient domain to the whole lattice. Explicitly, test the joint law of the inner and exterior spins against \(g\) times the sign of \(\gamma_L g\). The product law gives zero, and the sign depends only on the finite outer boundary of the cube. The total variation estimate tends to zero as the buffer grows. By the Gibbs identities and domination,
\[
 \int |\xi g|\,d\Pi(\xi)
 \le \int|\gamma_L g|\,d\rho
 \le \sum_P\int|\gamma_L g|\,d\mu_P\longrightarrow0 .
\]
Intersecting the probability-one events over countably many cylinder indicators and parity-preserving translations yields a support point invariant under all of them. Its realizing sequence can be chosen with the \(k\)-th domain containing the radius-\(k\) cube. This gives the claimed convergent counterexample to symmetry breaking.
