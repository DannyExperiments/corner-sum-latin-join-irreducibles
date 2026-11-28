# Join-irreducibles of the corner-sum Latin lattice

Carnevale and O’Brien ask in §7 for a characterization of the join-irreducible elements of their corner-sum Latin lattice. We give a nonredundant parametrization, a formula requiring at most six paths to evaluate any entry, and a local test on the original hypermatrix. All coordinate axes remain labelled.

### Definitions and statement

Let $n\geq1$ and $V=\{0,\ldots,n\}^3$. Write
$L(a,b)=\max(0,a+b-n)$ and $U(a,b)=\min(a,b)$.
An integer corner-sum array $C$ vanishes on each zero face. On each face with a coordinate equal to $n$, its value is the product of the other two coordinates. Along a positive unit edge with transverse coordinates $a,b$, its increment lies in $[L(a,b),U(a,b)]$. This is Definition 3.1 of Carnevale and O’Brien. Write $H=\Xi^{-1}(C)$ for the third mixed backward difference on $\{1,\ldots,n\}^3$. Its threefold prefix sum recovers $C$. In the authors’ Bruhat order, $H\preceq_B H'$ exactly when $C\geq C'$ entrywise. The join therefore takes the numerical minimum.

For $p=(i,j,k)$ define the two arrays
$$
m(p)=\max\{kL(i,j),\;ij-(n-k)U(i,j)\},\qquad
M(p)=\min\{kU(i,j),\;ij-(n-k)L(i,j)\}.
$$
These are the numerical minimum and maximum respectively. In particular, $M$ is the bottom element in the Bruhat order.

For two grid points $p,x$, choose any of the six orders of the three axes. Move from $p$ to $x$, completing the displacement along each axis in the chosen order. At a move of signed length $s$ with current transverse coordinates $a,b$, add $sU(a,b)$ for $s\geq0$ and $sL(a,b)$ for $s<0$. Let $B(p,x)$ be the smallest cost of these six paths. Zero-length moves contribute zero.

**Theorem.** For every interior point $p$ and every integer $m(p)\leq h<M(p)$, put
$$
J_{p,h}(x)=\min\{M(x),\ h+B(p,x)\}.
$$
The arrays $\Xi^{-1}(J_{p,h})$ are precisely the join-irreducibles of $(\Xi^{-1}(C_n),\preceq_B)$. Every join-irreducible occurs at exactly one pair $(p,h)$.

For recognition, suppose $H$ belongs to this lattice. At an interior point $x$ and an axis $r$, denote the other two axes by $s,t$ and set
$$
S_r(v;x)=\sum_{a=1}^{x_s}\sum_{b=1}^{x_t}
 H_{\{r:v,\;s:a,\;t:b\}},
$$
where the subscript specifies the index in each of the three coordinate positions. Mark $x$ if, for each of the three axes,
$$
S_r(x_r;x)<U(x_s,x_t),\qquad S_r(x_r+1;x)>L(x_s,x_t).
$$
Then $H$ is join-irreducible if and only if there is exactly one marked point. It is $p$ in the parametrization and $h=\Xi(H)(p)$.

### Extremes and unit moves

Along a line with endpoints $0$ and $ij$, the first $k$ steps and the remaining $n-k$ steps give the two lower and two upper bounds displayed in $m,M$. These bounds are attained simultaneously as arrays. Indeed $m$ is the maximum of $0,k(i+j-n),i(j+k-n),j(i+k-n)$ and $M$ is the minimum of $ij,ik,jk,n^2-n(i+j+k)+ij+ik+jk$. Both are symmetric in the coordinates. Holding $i,j$ fixed, each is a maximum or minimum of two affine functions of $k$ with slopes $L(i,j),U(i,j)$, so its increments are in the required interval. At $k=0,n$ it has the required values, since $nL(i,j)\leq ij\leq nU(i,j)$. Symmetry treats the other axes. These extrema also appear as (7) and (9) in the original paper.

Carnevale and O’Brien already describe covers of their lattice as single contiguous T-block moves immediately before Corollary 3.12. In corner-sum coordinates, a legal increase of one at an interior site requires exactly the six strict tests above. An incoming edge must have slack below its upper bound, and an outgoing edge must have slack above its lower bound. Each increment of $C$ through a plane is the corresponding rectangular prefix sum of $H$.

We will use a stronger unit-move fact. If $C\leq D$ numerically and $C\ne D$, there is a legal unit increase of $C$ at a point with $C(x)<D(x)$. To see this, put $F(i,j,k)=ijk/n$. Its increment on any edge incident to an interior point equals $ab/n$ for $0<a,b<n$. This lies strictly between $L(a,b)$ and $U(a,b)$, because $a,b$ and $(n-a),(n-b)$ are positive. If a deficient site is blocked by an incoming upper equality or an outgoing lower equality, the corresponding neighbor is also deficient by feasibility of $D$. Moving to that neighbor strictly decreases $C-F$. A deficient site cannot lie on a boundary face, and a finite descending walk must stop. At the endpoint there is a legal increase. Iteration connects $C$ to $D$ by unit moves. It follows that the immediate predecessors in the Bruhat order are exactly the legal numerical unit increases. A nonbottom element of a finite lattice is join-irreducible precisely when it has one immediate predecessor. This gives the recognition test, including the bottom case of zero marks.

### One cap generates each element in the classification

For a permitted pair $(p,h)$, consider the feasible arrays satisfying $C(p)\leq h$. This set contains $m$. Entrywise maximum preserves the edge inequalities and faces, so it has a greatest numerical element $J$. As $J\ne M$, the unit-move fact supplies a legal increase toward $M$. The increase must be at $p$ and must violate the cap, since $J$ was greatest. Thus $J(p)=h$ and $p$ is its sole legal increase.

Conversely, a join-irreducible $C$ has one legal increase $p$ and $h=C(p)<M(p)$. If $C$ were strictly below the greatest array satisfying that cap, the unit-move fact toward that greatest array would give an increase away from $p$. This is impossible. Thus $C$ is the greatest array with its cap. The recovery of $p$ and $h$ proves uniqueness. For $n=1$ the set of parameters and the set of join-irreducibles are both empty.

### Evaluating the cap by six paths

On the bidirected grid give a positive unit step weight $U(a,b)$ and its reverse weight $-L(a,b)$. An edge $u\to v$ of weight $w$ encodes $C(v)\leq C(u)+w$. No directed cycle has negative weight, since these inequalities telescope for any feasible array. Write $d(p,x)$ for the minimum path weight. The triangle inequalities show that $x\mapsto h+d(p,x)$ satisfies every edge bound, and so does its minimum with $M$. At a boundary point $b$, we have $h+d(p,b)\geq m(p)+d(p,b)\geq m(b)=M(b)$. The prescribed faces therefore hold. At $p$, the value of the minimum is $h$. Every feasible array satisfying the cap is bounded by $M(x)$ and by $h+d(p,x)$ along every path. Hence the greatest such array has value $\min\{M(x),h+d(p,x)\}$.

It remains to justify replacing all paths by six. If the cap formula gives $M(x)$, this replacement preserves the result since $B(p,x)\ge d(p,x)$. Suppose instead that $h+d(p,x)<M(x)$. A path of weight $w$ touching any boundary point $b$ satisfies
$$
h+w\ \geq\ h+m(b)-m(p)+M(x)-M(b)\ \geq\ M(x).
$$
The two differences bound its portions before and after $b$. Thus every minimizing path in this case avoids the boundary.

Group a minimizing path into straight nonzero segments, erasing immediate retracings whenever necessary. Such a retracing has nonnegative weight, and so erasing it preserves optimality. If some axis occurs twice, select two consecutive occurrences of that axis in the list restricted to that axis. Write $a,s,b$ for its entry coordinate, the plateau held during the intervening transverse moves, and its exit coordinate. Vary $s$ while keeping the signs of the two selected moves weakly the same. Its allowed interval has integer endpoints. For moves in the same direction the endpoints are $a,b$ in increasing order. For a peak they are $\max(a,b),n$, and for a trough they are $0,\min(a,b)$.

The two selected segment costs are affine in $s$. Each transverse segment has constant length and constant other transverse coordinate $c$. Its cost is a positive multiple of $\min(s,c)$ or of $-\max(0,s+c-n)$, both concave in $s$. The total cost is therefore minimized at an endpoint of the plateau interval. Selecting such an endpoint preserves optimality. A boundary endpoint is impossible in the case under consideration. At least one of the two selected segments consequently becomes zero. Erase it and coalesce or cancel consecutive collinear moves. This reduces the number of nonzero segments and preserves optimality. Repetition leaves at most one segment on each axis. Its cost is one of the six used in $B(p,x)$. This proves the displayed formula. The cap is essential to the argument, and the uncapped grid distance can be smaller than $B$.

### The order on the parameters

As an additional consequence, for any two allowed pairs,
$$
\Xi^{-1}(J_{p,h})\preceq_B\Xi^{-1}(J_{q,g})
\quad\Longleftrightarrow\quad g+B(q,p)\leq h.
$$
Indeed the Bruhat comparison asks whether $J_{q,g}$ is numerically at most the greatest feasible array with cap $(p,h)$. It suffices and is necessary that $J_{q,g}(p)\le h$. Since $h<M(p)$, the six-path formula gives the stated comparison.

### Worked examples

Take $n=6$, $p=(1,2,3)$, $h=0$ and $x=(3,3,2)$. Reading the routes in the order $ijk,ikj,jik,jki,kij,kji$, their costs are $7,6,7,5,6,5$. For example, $jki$ adds $1$ along $j$, contributes $0$ along the negative $k$ step and adds $4$ along $i$. Thus $B(p,x)=5$ and $J_{p,h}(x)=\min(6,0+5)=5$.

At $n=5$, with $p=(1,1,1)$, $h=0$, $x=(2,2,3)$, the six routes cost $6,5,6,5,5,5$. The route through $(0,1,1),(0,2,1),(0,2,3)$ reaches $x$ at cost $4$. Here $M(x)=4$, so both constructions give $J_{p,h}(x)=4$. The cost $4$ is the unrestricted minimum: since $m(p)=h=0$ and a boundary path costs at least $M(x)-m(p)=4$, any cheaper path would avoid the boundary and could be shortened to one of the six routes by the plateau argument above.

### Scope and precedents

The theorem treats all inverse corner-sum hypermatrices in the authors’ lattice, including members outside the Latin squares and alternating sign hypermatrices. It answers their first question in §7. Their second question concerns a different completion. The finite checks accompanying this proof test its implementation; the arguments above establish the result for all positive orders.

- A. Carnevale and C. O'Brien, *A Bruhat order for Latin squares and alternating sign hypermatrices*, Definition 3.1, Theorem 3.11, Lemma 4.1 and §7, 2026. [Paper](https://arxiv.org/abs/2605.25727)
- S. Felsner and K. Knauer, *Distributive Lattices, Polyhedra, and Generalized Flows*. This supplies general background on lattices of graph potentials. The shortest-path upper envelope and the finite-lattice one-cover criterion are standard. The grid classification, including the explicit six-path formula above, specializes these tools to this lattice. [Paper](https://arxiv.org/abs/0811.1541)

- S. Felsner and K. Knauer, *ULD-Lattices and Delta-Bonds*, especially Lemma 9 and §4.4, develops unit pushes for graph potentials. [Paper](https://arxiv.org/abs/0807.1217)
- D. Eppstein, E. Mumford, B. Speckmann and K. Verbeek, *Area-universal and constrained rectangular layouts*, Lemma 9, uses a flippable item and a flip count to represent a join-irreducible for rectangular layouts. The idea of marking an item and capping its level has this precedent. The grid bounds, the six-path evaluation, and the inverse-array prefix criterion are specific to the lattice treated here. [Paper](https://ics.uci.edu/~eppstein/pubs/EppMumSpe-SJC-12.pdf)
