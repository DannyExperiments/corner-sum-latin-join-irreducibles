# Independent priority review of the corner-sum join-irreducibles

## Finding

High confidence in the theorem as a response to the first question in Carnevale–O’Brien §7. Moderate confidence in public novelty of the clipped six-axis-order formula. The general threshold construction, its abstract order relation, and the six-slack recognition test follow directly from earlier methods and the source’s cover description. Priority over private or unindexed results is unknown.

## What the original paper already establishes

The arXiv record displayed v1 only on 29 November 2026, submitted 25 May 2026. Section 7, printed p. 32, asks for the join-irreducibles of the inverse corner-sum lattice in the specified Bruhat order. It asks separately for the Dedekind–MacNeille completion of the Latin-square Bruhat poset. The preceding results give the numerical extrema in §4, single-contiguous-T-block covers on printed p. 15, the equivalence between edge increments and rectangular plane-prefix sums in Lemma 5.3, and one infinite family of examples in Lemma 5.1 and Theorem 5.2. The latter is the packet's cap of 3 at (2,2,2) for n ≥ 4. [arXiv version record](https://arxiv.org/abs/2605.25727) · [Question](https://arxiv.org/pdf/2605.25727#page=32) · [Covers](https://arxiv.org/pdf/2605.25727#page=15) · [Example](https://arxiv.org/pdf/2605.25727#page=23)

The original cover assertion already yields a saturated unit chain between any pair of comparable arrays, and testing the six incident inequalities for a unit numerical increase is immediate. The packet’s strict potential gives a self-contained proof of that cover property.

## Checked diagram and proof boundary

```text
Repeat an axis r while the other axes change in the middle:

entry r=a ── move r ──► plateau r=s ── transverse moves ──► r=s ── move r ──► exit r=b
                         vary s with the end moves' signs fixed

same direction   s between a and b
peak             s between max(a,b) and n
trough           s between 0 and min(a,b)
```

The two end costs are affine in s. A transverse segment contributes a nonnegative multiple of either min(s,c) or −max(0,s+c−n), both concave. At an interval endpoint the modified path either removes an r-segment or meets the boundary. The feasibility inequalities for the extremal arrays m and M imply that any path through a boundary point z has cost at least m(z)−m(p)+M(x)−M(z)=M(x)−m(p). Thus h plus its cost is at least M(x). Whenever h+d(p,x)<M(x), a shortest path cannot use that endpoint of the interval. Choose an optimal path with the fewest segments and move the plateau to an endpoint of minimum cost. Removing a segment contradicts minimality whenever an axis repeats. This independently checks why the formula uses six path costs and why clipping is essential.

For arbitrary difference constraints, write an arc u→v of weight w for C(v)≤C(u)+w. The implication C(u)≤h ⇒ C(v)≤h+w propagates by path concatenation. In a finite coordinatewise lattice with single-site unit covers, the greatest numerical array under C(p)≤h is meet-irreducible numerically, hence join-irreducible in the Bruhat order. Its only feasible unit increase must happen at p with C(p)=h. Conversely, for an array with only one increase, a saturated chain upward to the greatest array satisfying the cap must start by crossing it, unless the original array is already that greatest one. The induced order is ordinary implication between threshold caps. Replacing that generic test with at most six explicit costs is the specialized step.

The number of labels is Σₚ(M(p)−m(p)), already the lattice rank computed in the original paper’s Theorem 4.8. Its identification with the number of join-irreducibles follows for any finite distributive lattice from representation by order ideals. The two-dimensional bigrassmannian classification cited in §7 is an earlier characterization for another lattice. [Rank formula](https://arxiv.org/pdf/2605.25727#page=22) · [Two-dimensional precedent and sources](https://arxiv.org/pdf/2605.25727#page=32)

## Closest external precedents and search scope

Felsner–Knauer’s *Distributive Lattices, Polyhedra, and Generalized Flows* gives the graph-potential framework containing these constraints. Their earlier *ULD-Lattices and Δ-Bonds*, Lemma 9, proves unit vertex pushes after rigid edges are contracted. Eppstein–Mumford–Speckmann–Verbeek’s *Area-universal and constrained rectangular layouts*, Lemmas 8 and 9 on printed p. 551, has an especially close precedent. It parametrizes join-irreducibles by feature and integer flip count, describes the order in terms of whether one threshold forces another, and realizes each label by exhausting permitted moves subject to the selected threshold. Its graph and constraints are those of rectangular layouts. [Distributive polyhedra](https://arxiv.org/abs/0811.1541) · [Δ-bonds](https://page.math.tu-berlin.de/~felsner/Paper/uld.pdf) · [Rectangular layouts](https://ics.uci.edu/~eppstein/pubs/EppMumSpe-SJC-12.pdf#page=15)

Searches used the arXiv identifier, title, author and join-irreducible terms, monotone hypertriangles, and variants of the six-path grid optimization. I found the original paper, secondary descriptions, and generic graph-potential or grid-path sources. The primary sources examined give no earlier six-axis-order rule for this lattice or later publicly indexed answer to the exact question. The packet supplies a complete answer at the stated scope. A defensible novelty statement is “an explicit all-order characterization with a clipped formula using at most six coordinate-order paths for each entry.” The searches establish the sources examined and the visible arXiv version, with incomplete coverage of possible subsequent work.
