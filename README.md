# Join-irreducibles of the corner-sum Latin lattice

[![Repository verification](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/verify.yml)
[![Partial Lean check · boundary clipping](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/lean.yml)
[![Finite lattice replay](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/corner-sum-latin-join-irreducibles/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24636597-blue)](https://doi.org/10.5281/zenodo.24636597)

A complete all-order characterization of the join-irreducibles of the Carnevale–O’Brien inverse corner-sum lattice in Bruhat order. Each join-irreducible is uniquely specified by an interior coordinate and an integer height. Its corner sums can be recovered using at most six axis-order path costs per entry, followed by clipping at the numerical maximum. The proof also gives a six-inequality recognition rule on rectangular prefixes of the original hypermatrix. [Source question, §7, printed p. 32](https://arxiv.org/pdf/2605.25727#page=32)

![Two examples illustrating the six coordinate orders and a cheaper boundary detour whose cost ties after clipping](figures/guide.gif)

[Read the full proof in Markdown](proof/PROOF.md) · [Download the typeset proof](paper/main.pdf) · [Read the diagram guide](figures/README.md)

The all-order proof uses the concavity of the total cost when a path repeats a coordinate axis. Moving the intermediate coordinate to an endpoint either eliminates a segment or visits a boundary face. A boundary visit can attain the ceiling but cannot lower the clipped value. The two-dimensional Bruhat and general graph-potential precedents are discussed in the [priority review](audits/PRIORITY.md).

The theorem addresses the first question in §7. A separate result enumerates order-five arrays. The Dedekind–MacNeille completion question concerns the Latin-square Bruhat poset. The [finite replay](REPRODUCIBILITY.md) checks small orders against exhaustive enumeration and independent shortest-path algorithms.

The [Lean formalization](formalization/) checks the boundary-clipping lemma: a path visiting a boundary point cannot lower the clipped entry. The join-irreducible classification and six-path reduction are proved in the manuscript.

Internally reviewed, not peer reviewed.
